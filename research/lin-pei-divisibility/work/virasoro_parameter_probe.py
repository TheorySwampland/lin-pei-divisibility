"""Symbolic-central-charge continuation of the certified c=24 calculation."""

from functools import lru_cache
import json
import pickle
from pathlib import Path

from virasoro_contraction_probe import Virasoro, sp


class ParameterVirasoro(Virasoro):
    def __init__(self):
        super().__init__(24)
        self.charge = sp.Symbol("c")

    @lru_cache(None)
    def act(self, mode, state):
        return {term: sp.expand(value)
                for term, value in super().act(mode, state).items() if value != 0}

    @lru_cache(None)
    def vertex(self, state, index, target):
        return {term: sp.expand(value)
                for term, value in super().vertex(state, index, target).items()
                if value != 0}


def main():
    vir = ParameterVirasoro()
    data = json.loads(Path(__file__).with_name(
        "virasoro_derivative_certificate.json").read_text())
    a13 = vir.product({(2, 2): 1}, 0, {(5, 5): 1})
    print("Symbolic a13 terms", len(a13), flush=True)
    target = vir.derivative(vir.trace_sum(vir.product(a13, 1, a13)))
    print("Symbolic target ready; maximal jet", max(target), flush=True)
    traces = []
    labels = []
    for number, row in enumerate(data["rows"], 1):
        left, right = tuple(row["left"]), tuple(row["right"])
        trace = vir.trace_sum(vir.vertex(left, 1, right))
        traces.append(trace)
        labels.append((left, right))
        print("Symbolic contraction", number, "max jet", max(trace), flush=True)
    destination = Path("/tmp/lin-pei-virasoro-parameter-trace.pickle")
    destination.write_bytes(pickle.dumps((vir.charge, vir.x, vir.y,
                                         target, traces, labels)))
    print("Saved exact symbolic trace data.", flush=True)


if __name__ == "__main__":
    main()
