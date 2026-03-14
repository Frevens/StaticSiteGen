from enum import Enum
import re

def markdown_to_blocks(markdown):
    blocks = markdown.split("\n\n")

    cleaned_blocks = []

    for block in blocks:
        stripped = block.strip()
        if stripped != "":
            cleaned_blocks.append(stripped)

    return cleaned_blocks


class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UNORDERED_LIST = "unordered_list"
    ORDERED_LIST = "ordered_list"

def block_to_block_type(block):

    lines = block.split("\n")

    # heading
    if block.startswith("#"):
        return BlockType.HEADING

    # code
    if block.startswith("```") and block.endswith("```"):
        return BlockType.CODE

    # quote
    if all(line.startswith(">") for line in lines):
        return BlockType.QUOTE

    # unordered list
    if all(line.startswith("- ") for line in lines):
        return BlockType.UNORDERED_LIST

    # ordered list
    ordered = True
    for i, line in enumerate(lines):
        if not line.startswith(f"{i+1}. "):
            ordered = False
            break
    if ordered:
        return BlockType.ORDERED_LIST

    return BlockType.PARAGRAPH