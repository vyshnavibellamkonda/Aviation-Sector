import json
import unittest
from pathlib import Path


NOTEBOOK_PATH = (
    Path(__file__).resolve().parents[1]
    / "Final_Algorithm_Aviation_Warehouse.ipynb"
)


def load_graph_class():
    notebook = json.loads(NOTEBOOK_PATH.read_text(encoding="utf-8"))
    namespace = {}

    for cell in notebook["cells"]:
        source = "".join(cell.get("source", []))
        if "def distance(" in source or "class Graph:" in source:
            exec(compile(source, str(NOTEBOOK_PATH), "exec"), namespace)

    return namespace["Graph"]


Graph = load_graph_class()


class RouteValidationTests(unittest.TestCase):
    def setUp(self):
        self.graph = Graph(
            {"Origin": [("Destination", 12)], "Destination": []},
            [0, 0],
            [0, 1],
            ["Origin", "Destination"],
        )

    def test_unknown_city_raises_clear_error(self):
        with self.assertRaisesRegex(ValueError, "Unknown city: Missing"):
            self.graph.a_star_algorithm("Missing", "Destination")

    def test_valid_route_keeps_path_and_distance(self):
        self.assertEqual(
            self.graph.a_star_algorithm("Origin", "Destination"),
            (["Origin", "Destination"], 12),
        )

    def test_disconnected_cities_return_no_route(self):
        disconnected_graph = Graph(
            {"Origin": [], "Destination": []},
            [0, 0],
            [0, 1],
            ["Origin", "Destination"],
        )
        self.assertIsNone(
            disconnected_graph.a_star_algorithm("Origin", "Destination")
        )


if __name__ == "__main__":
    unittest.main()
