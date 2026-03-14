import unittest
from textnode import TextNode, TextType
from inline_markdown import (
    split_nodes_delimiter,
    extract_markdown_images,
    extract_markdown_links,
    split_nodes_image,
    split_nodes_link,
    text_to_textnodes,  
)


class TestSplitNodesDelimiter(unittest.TestCase):

    def test_code(self):
        node = TextNode("This is `code` text", TextType.TEXT)

        nodes = split_nodes_delimiter([node], "`", TextType.CODE)

        self.assertEqual(nodes[0].text, "This is ")
        self.assertEqual(nodes[1].text, "code")
        self.assertEqual(nodes[1].text_type, TextType.CODE)
        self.assertEqual(nodes[2].text, " text")

    def test_bold(self):
        node = TextNode("Hello **world**!", TextType.TEXT)

        nodes = split_nodes_delimiter([node], "**", TextType.BOLD)

        self.assertEqual(nodes[1].text_type, TextType.BOLD)
        self.assertEqual(nodes[1].text, "world")

    def test_no_delimiter(self):
        node = TextNode("plain text", TextType.TEXT)

        nodes = split_nodes_delimiter([node], "`", TextType.CODE)

        self.assertEqual(len(nodes), 1)
        self.assertEqual(nodes[0].text, "plain text")

    def test_invalid_markdown(self):
        node = TextNode("This is `broken markdown", TextType.TEXT)

        with self.assertRaises(Exception):
            split_nodes_delimiter([node], "`", TextType.CODE)

    def test_multiple_styles(self):
        text = "This has **bold** and **more bold**"

        nodes = text_to_textnodes(text)

        self.assertEqual(
            nodes,
            [
                TextNode("This has ", TextType.TEXT),
                TextNode("bold", TextType.BOLD),
                TextNode(" and ", TextType.TEXT),
                TextNode("more bold", TextType.BOLD),
            ]
        )
class TestMarkdownExtract(unittest.TestCase):

    def test_extract_markdown_images(self):
        matches = extract_markdown_images(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)"
        )

        self.assertListEqual(
            [("image", "https://i.imgur.com/zjjcJKZ.png")],
            matches
        )

    def test_extract_multiple_images(self):
        matches = extract_markdown_images(
            "![a](url1) and ![b](url2)"
        )

        self.assertListEqual(
            [("a", "url1"), ("b", "url2")],
            matches
        )

    def test_extract_markdown_links(self):
        matches = extract_markdown_links(
            "Visit [boot.dev](https://boot.dev)"
        )

        self.assertListEqual(
            [("boot.dev", "https://boot.dev")],
            matches
        )

    def test_extract_multiple_links(self):
        matches = extract_markdown_links(
            "Links [a](url1) and [b](url2)"
        )

        self.assertListEqual(
            [("a", "url1"), ("b", "url2")],
            matches
        )

class TestSplitNodesImage(unittest.TestCase):

    def test_split_images(self):
        node = TextNode(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)",
            TextType.TEXT,
        )

        nodes = split_nodes_image([node])

        self.assertEqual(
            nodes,
            [
                TextNode("This is text with an ", TextType.TEXT),
                TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png")
            ]
        )
    def test_ignore_non_text_nodes(self):
        node = TextNode("image", TextType.IMAGE, "https://img.com/a.png")

        nodes = split_nodes_image([node])

        self.assertEqual(nodes, [node])
    def test_adjacent_images(self):
        node = TextNode(
            "![a](url1)![b](url2)",
            TextType.TEXT
        )

        nodes = split_nodes_image([node])

        self.assertEqual(
            nodes,
            [
                TextNode("a", TextType.IMAGE, "url1"),
                TextNode("b", TextType.IMAGE, "url2"),
            ]
        )    

class TestSplitNodesLink(unittest.TestCase):

    def test_split_links(self):
        node = TextNode(
            "This is a [link](https://boot.dev)",
            TextType.TEXT,
        )

        nodes = split_nodes_link([node])

        self.assertEqual(nodes[0], TextNode("This is a ", TextType.TEXT))
        self.assertEqual(nodes[1], TextNode("link", TextType.LINK, "https://boot.dev"))

    def test_link_in_middle(self):
        node = TextNode(
            "hello [site](url) world",
            TextType.TEXT
        )

        nodes = split_nodes_link([node])

        self.assertEqual(
            nodes,
            [
                TextNode("hello ", TextType.TEXT),
                TextNode("site", TextType.LINK, "url"),
                TextNode(" world", TextType.TEXT),
            ]
        )
    def test_adjacent_links(self):
        node = TextNode(
            "[a](url1)[b](url2)",
            TextType.TEXT
        )

        nodes = split_nodes_link([node])

        self.assertEqual(
            nodes,
            [
                TextNode("a", TextType.LINK, "url1"),
                TextNode("b", TextType.LINK, "url2"),
            ]
        )

class TestTextToTextNodes(unittest.TestCase):

    def test_text_to_textnodes(self):
        text = (
            "This is **text** with an _italic_ word "
            "and a `code block` and an "
            "![obi wan image](https://i.imgur.com/fJRm4Vk.jpeg) "
            "and a [link](https://boot.dev)"
        )

        nodes = text_to_textnodes(text)

        self.assertEqual(
            nodes,
            [
                TextNode("This is ", TextType.TEXT),
                TextNode("text", TextType.BOLD),
                TextNode(" with an ", TextType.TEXT),
                TextNode("italic", TextType.ITALIC),
                TextNode(" word and a ", TextType.TEXT),
                TextNode("code block", TextType.CODE),
                TextNode(" and an ", TextType.TEXT),
                TextNode("obi wan image", TextType.IMAGE, "https://i.imgur.com/fJRm4Vk.jpeg"),
                TextNode(" and a ", TextType.TEXT),
                TextNode("link", TextType.LINK, "https://boot.dev"),
            ],
        )
    def test_plain_text(self):
        text = "Just normal text"

        nodes = text_to_textnodes(text)

        self.assertEqual(
            nodes,
            [
                TextNode("Just normal text", TextType.TEXT)
            ]
        )
    def test_image_and_link(self):
        text = "![img](url) and [site](link)"

        nodes = text_to_textnodes(text)

        self.assertEqual(
            nodes,
            [
                TextNode("img", TextType.IMAGE, "url"),
                TextNode(" and ", TextType.TEXT),
                TextNode("site", TextType.LINK, "link"),
            ]
        )


if __name__ == "__main__":
    unittest.main()