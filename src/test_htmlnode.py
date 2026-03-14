import unittest
from htmlnode import HTMLNode, LeafNode, ParentNode


class TestHTMLNode(unittest.TestCase):

    def test_props_to_html_single_prop(self):
        node = HTMLNode("a", "link", None, {"href": "https://google.com"})
        self.assertEqual(node.props_to_html(), ' href="https://google.com"')

    def test_props_to_html_multiple_props(self):
        node = HTMLNode(
            "a",
            "link",
            None,
            {
                "href": "https://google.com",
                "target": "_blank",
            }
        )

        result = node.props_to_html()

        self.assertIn(' href="https://google.com"', result)
        self.assertIn(' target="_blank"', result)

    def test_props_to_html_no_props(self):
        node = HTMLNode("p", "hello")
        self.assertEqual(node.props_to_html(), "")

class TestLeafNode(unittest.TestCase):

    def test_leaf_to_html_p(self):
        node = LeafNode("p", "Hello, world!")
        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")

    def test_leaf_to_html_anchor(self):
        node = LeafNode("a", "Click me!", {"href": "https://google.com"})
        self.assertEqual(
            node.to_html(),
            '<a href="https://google.com">Click me!</a>'
        )

    def test_leaf_no_tag(self):
        node = LeafNode(None, "Just text")
        self.assertEqual(node.to_html(), "Just text")

    def test_leaf_multiple_props(self):
        node = LeafNode(
            "a",
            "Google",
            {
                "href": "https://google.com",
                "target": "_blank"
            }
        )

        result = node.to_html()

        self.assertIn("<a", result)
        self.assertIn('href="https://google.com"', result)
        self.assertIn('target="_blank"', result)
        self.assertIn(">Google</a>", result)

    def test_leaf_no_value(self):
        node = LeafNode("p", None)

        with self.assertRaises(ValueError):
            node.to_html()

class TestParentNode(unittest.TestCase):

    def test_to_html_with_children(self):
        child_node = LeafNode("span", "child")
        parent_node = ParentNode("div", [child_node])

        self.assertEqual(
            parent_node.to_html(),
            "<div><span>child</span></div>"
        )

    def test_to_html_with_grandchildren(self):
        grandchild_node = LeafNode("b", "grandchild")
        child_node = ParentNode("span", [grandchild_node])
        parent_node = ParentNode("div", [child_node])

        self.assertEqual(
            parent_node.to_html(),
            "<div><span><b>grandchild</b></span></div>"
        )

    def test_multiple_children(self):
        node = ParentNode(
            "p",
            [
                LeafNode("b", "Bold"),
                LeafNode(None, " text "),
                LeafNode("i", "italic"),
            ],
        )

        self.assertEqual(
            node.to_html(),
            "<p><b>Bold</b> text <i>italic</i></p>"
        )

    def test_missing_tag(self):
        node = ParentNode(None, [LeafNode("b", "text")])

        with self.assertRaises(ValueError):
            node.to_html()

    def test_missing_children(self):
        node = ParentNode("div", None)

        with self.assertRaises(ValueError):
            node.to_html()



if __name__ == "__main__":
    unittest.main()