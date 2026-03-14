import unittest

from markdown_to_html import markdown_to_html_node



class TestMarkdownToHTML(unittest.TestCase):

    def test_paragraphs(self):
        md = """
This is **bolded** paragraph
text in a p
tag here

This is another paragraph with _italic_ text and `code` here

"""

        node = markdown_to_html_node(md)

        html = node.to_html()

        self.assertEqual(
            html,
            "<div><p>This is <b>bolded</b> paragraph text in a p tag here</p><p>This is another paragraph with <i>italic</i> text and <code>code</code> here</p></div>",
        )

    def test_codeblock(self):
        md = """

```
This is text that _should_ remain
the **same** even with inline stuff
```
"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><pre><code>This is text that _should_ remain\nthe **same** even with inline stuff\n</code></pre></div>",
        )

    def test_heading(self):
        md = "# Title"

        node = markdown_to_html_node(md)

        html = node.to_html()

        self.assertEqual(html, "<div><h1>Title</h1></div>")

    def test_heading_with_inline(self):
        md = "# Hello **world**"

        node = markdown_to_html_node(md)
        html = node.to_html()

        self.assertEqual(
            html,
            "<div><h1>Hello <b>world</b></h1></div>",
        )

    def test_list_with_inline(self):
        md = """
- hello **world**
- this is _italic_
"""

        node = markdown_to_html_node(md)
        html = node.to_html()

        self.assertEqual(
            html,
            "<div><ul><li>hello <b>world</b></li><li>this is <i>italic</i></li></ul></div>",
        )
    def test_quote_with_inline(self):
        md = """
> hello **world**
> another line
"""

        node = markdown_to_html_node(md)
        html = node.to_html()

        self.assertEqual(
            html,
            "<div><blockquote>hello <b>world</b> another line</blockquote></div>",
        )