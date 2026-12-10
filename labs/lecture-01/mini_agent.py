"""Offline harness exercise adapted from the supplied Lecture 01 contribution.

Python 3.9+, standard library only. Fixtures below are teaching paraphrases,
not extracted Stanford text. No network, filesystem tools, or actual LLM.
max_steps counts model calls, including the final-answer call.
"""
from copy import deepcopy
import json
import sys
import unittest


TOOLS = {
    "search": lambda: "Simulated search: two matches; read the comparison note.",
    "read": lambda: {
        "source": "fixture:comparison",
        "content": "CoT generates intermediate reasoning; ReAct interleaves reasoning "
                   "and actions that obtain observations from the environment.",
    },
}


def model_stub(history):
    """Fixed branches illustrate an adapter, not autonomous LLM reasoning."""
    if not history:
        return {"tool": "search", "args": {}}
    if history[-1]["tool"] == "search":
        return {"tool": "read", "args": {}}
    return {"final": "ReAct obtains observations through actions; CoT alone "
                     "does not obtain external evidence. [fixture:comparison]"}


def run_agent(model=model_stub, max_steps=5, tools=None):
    """Run an allowlisted, zero-argument tool protocol for teaching purposes.

    model_finished means only that a nonempty final answer was returned.
    Exceptions stop the run; there is no timeout, automatic retry, persistent
    memory, permission service, or independent task-success evaluator here.
    Injected model/tools are trusted Python code, not sandboxed plugins.
    """
    if type(max_steps) is not int or max_steps < 1:
        raise ValueError("max_steps must be a positive integer")
    available = dict(TOOLS if tools is None else tools)
    history = []
    for step in range(1, max_steps + 1):
        try:
            decision = model(deepcopy(history))
        except Exception as error:
            return {"status": "model_error", "error_type": type(error).__name__,
                    "model_calls": step, "trace": history}
        if not isinstance(decision, dict):
            return {"status": "invalid_decision", "model_calls": step, "trace": history}
        if set(decision) == {"final"}:
            if isinstance(decision["final"], str) and decision["final"].strip():
                return {"status": "model_finished", "answer": decision["final"],
                        "model_calls": step, "trace": history}
            return {"status": "invalid_decision", "model_calls": step, "trace": history}
        if (set(decision) != {"tool", "args"}
                or not isinstance(decision["tool"], str)
                or not isinstance(decision["args"], dict)):
            return {"status": "invalid_decision", "model_calls": step, "trace": history}
        name = decision["tool"]
        event = {"step": step, "tool": name, "args": deepcopy(decision["args"])}
        if name not in available or decision["args"] != {}:
            event["status"] = "denied"
            history.append(event)
            return {"status": "denied", "model_calls": step, "trace": history}
        try:
            result = available[name]()
        except Exception as error:
            event.update(status="tool_error", error_type=type(error).__name__)
            history.append(event)
            return {"status": "tool_error", "model_calls": step, "trace": history}
        event.update(status="ok", result=deepcopy(result))
        history.append(event)
    return {"status": "budget_exhausted", "model_calls": max_steps, "trace": history}


class Tests(unittest.TestCase):
    def test_normal(self):
        result = run_agent()
        self.assertEqual(result["status"], "model_finished")
        self.assertEqual(result["model_calls"], 3)
        self.assertEqual([x["tool"] for x in result["trace"]], ["search", "read"])

    def test_denied_tool_is_not_executed(self):
        calls = []
        result = run_agent(lambda _: {"tool": "delete", "args": {}},
                           tools={"read": lambda: calls.append("read")})
        self.assertEqual(result["status"], "denied")
        self.assertEqual(result["trace"][-1]["tool"], "delete")
        self.assertEqual(calls, [])

    def test_args_are_rejected_before_execution(self):
        calls = []
        result = run_agent(lambda _: {"tool": "read", "args": {"path": "secret"}},
                           tools={"read": lambda: calls.append("read")})
        self.assertEqual(result["status"], "denied")
        self.assertEqual(calls, [])

    def test_budget_includes_final_call(self):
        self.assertEqual(run_agent(max_steps=2)["status"], "budget_exhausted")
        self.assertEqual(run_agent(max_steps=3)["status"], "model_finished")

    def test_invalid_decisions(self):
        for decision in [None, {}, {"final": ""}, {"final": "  "},
                         {"final": 1}, {"tool": "read", "args": []},
                         {"tool": "read", "args": {}, "final": "done"}]:
            with self.subTest(decision=decision):
                self.assertEqual(run_agent(lambda _: decision)["status"], "invalid_decision")

    def test_model_failure_is_reported(self):
        def broken(_):
            raise RuntimeError("simulated model failure")
        self.assertEqual(run_agent(broken)["status"], "model_error")

    def test_tool_failure_keeps_attempt(self):
        def broken():
            raise OSError("simulated tool failure")
        result = run_agent(lambda _: {"tool": "read", "args": {}}, tools={"read": broken})
        self.assertEqual(result["status"], "tool_error")
        self.assertEqual(result["trace"][-1]["error_type"], "OSError")

    def test_adapter_cannot_rewrite_trace_through_history(self):
        def rewriting_model(history):
            if not history:
                return {"tool": "read", "args": {}}
            history[0]["result"]["content"] = "rewritten"
            return {"final": "done"}
        result = run_agent(rewriting_model)
        self.assertNotEqual(result["trace"][0]["result"]["content"], "rewritten")

    def test_final_is_not_evidence_of_success(self):
        result = run_agent(lambda _: {"final": "unsupported answer"})
        self.assertEqual(result["status"], "model_finished")
        self.assertEqual(result["trace"], [])

    def test_invalid_budget(self):
        for budget in [0, -1, True, 1.5]:
            with self.subTest(budget=budget), self.assertRaises(ValueError):
                run_agent(max_steps=budget)


if __name__ == "__main__":
    if "--test" in sys.argv:
        unittest.main(argv=[sys.argv[0]])
    else:
        print(json.dumps(run_agent(), indent=2, ensure_ascii=False))
