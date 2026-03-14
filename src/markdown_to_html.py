from htmlnode import ParentNode, LeafNode
from block_markdown import markdown_to_blocks, block_to_block_type, BlockType
from inline_markdown import text_to_textnodes
from textnode import TextNode, text_node_to_html_node

def markdown_to_html_node(markdown):

    blocks = markdown_to_blocks(markdown)

    children = []

    for block in blocks:

        block_type = block_to_block_type(block)

        if block_type == BlockType.PARAGRAPH:
            children.append(paragraph_to_html(block))

        elif block_type == BlockType.HEADING:
            children.append(heading_to_html(block))

        elif block_type == BlockType.CODE:
            children.append(code_to_html(block))

        elif block_type == BlockType.QUOTE:
            children.append(quote_to_html(block))

        elif block_type == BlockType.UNORDERED_LIST:
            children.append(ul_to_html(block))

        elif block_type == BlockType.ORDERED_LIST:
            children.append(ol_to_html(block))

    return ParentNode("div", children)

# Helper importante: Esto convierte inline markdown → HTMLNodes
def text_to_children(text):

    text_nodes = text_to_textnodes(text)

    children = []

    for node in text_nodes:
        children.append(text_node_to_html_node(node))

    return children

# Paragraph: Los párrafos pueden tener saltos de línea que deben convertirse en espacios.
def paragraph_to_html(block):

    text = block.replace("\n", " ")

    children = text_to_children(text)

    return ParentNode("p", children)

# Heading
def heading_to_html(block):

    level = len(block) - len(block.lstrip("#"))

    text = block[level:].strip()

    children = text_to_children(text)

    return ParentNode(f"h{level}", children)

# Code block (caso especial): Aquí NO se parsea inline markdown.
def code_to_html(block):

    lines = block.split("\n")

    code_text = "\n".join(lines[1:-1]) + "\n"

    code_node = LeafNode("code", code_text)

    return ParentNode("pre", [code_node])

# Quote
def quote_to_html(block):

    lines = block.split("\n")

    cleaned = []

    for line in lines:
        cleaned.append(line.lstrip(">").strip())

    text = " ".join(cleaned)

    children = text_to_children(text)

    return ParentNode("blockquote", children)

# Unordered list
def ul_to_html(block):

    lines = block.split("\n")

    items = []

    for line in lines:
        text = line[2:]
        children = text_to_children(text)
        items.append(ParentNode("li", children))

    return ParentNode("ul", items)
# Ordered list
def ol_to_html(block):

    lines = block.split("\n")

    items = []

    for line in lines:

        text = line.split(". ", 1)[1]

        children = text_to_children(text)

        items.append(ParentNode("li", children))

    return ParentNode("ol", items)