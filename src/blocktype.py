from enum import Enum
from markdown_blocks import markdown_to_blocks
from htmlnode import HTMLNode, ParentNode
from extraction import text_to_textnodes
from textnode import text_node_to_html_node, TextNode, TextType

class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UNORDERED_LIST = "unordered_list"
    ORDERED_LIST = "ordered_list"

def block_to_block_type(block):
    if block.startswith("#"):
        return BlockType.HEADING
    if block.startswith("```\n") and block.endswith("```"):
        return BlockType.CODE
    if block.startswith(">"):
        is_quote = True
        splits = block.split("\n")
        for split in splits:
            if not split.startswith(">"):
                is_quote = False
                break
            return BlockType.QUOTE
    if block.startswith("- "):
        is_unordered = True
        splits = block.split("\n")
        for split in splits:
            if not split.startswith("- "):
                is_unordered = False
                break
            return BlockType.UNORDERED_LIST
    if block.startswith("1. "):
        is_ordered = True
        expected = 1
        splits = block.split("\n")
        for split in splits:
            if not split.startswith(f"{expected}. "):
                is_ordered = False
                break
            expected += 1
        if is_ordered:
            return BlockType.ORDERED_LIST
    else:
        return BlockType.PARAGRAPH
    
def text_to_children(text):
    htmlnodes = []
    nodes = text_to_textnodes(text)
    for node in nodes:
        htmlnodes.append(text_node_to_html_node(node))
    return htmlnodes


def markdown_to_html_node(markdown):
    block_list = []
    blocks = markdown_to_blocks(markdown)
    for block in blocks:
        type = block_to_block_type(block)
        if type == BlockType.PARAGRAPH:
            cleaned = " ".join(block.split("\n"))
            children = text_to_children(cleaned)
            block_list.append(ParentNode("p", children))
        if type == BlockType.HEADING:
            splitted = block.split(" ", 1)
            level = len(splitted[0])
            tag = "h" + str(level)
            children = text_to_children(splitted[1])
            block_list.append(ParentNode(tag, children))
        if type == BlockType.CODE:
            stripped = block[4:-3]
            raw_node = TextNode(stripped, TextType.TEXT)
            child = text_node_to_html_node(raw_node)
            code_node = ParentNode("code", [child])
            pre_node = ParentNode("pre", [code_node])
            block_list.append(pre_node)
        if type == BlockType.QUOTE:
            splitted = block.split("\n")
            cleaned_lines = []
            for split in splitted:
                if split.startswith(">"):
                    cleaned = split[2:]
                    cleaned_lines.append(cleaned)

            result = " ".join(cleaned_lines)
            children = text_to_children(result)
            block_list.append(ParentNode("blockquote", children))
        if type == BlockType.UNORDERED_LIST:
            lines = block.split("\n")
            list_items = []
            for line in lines:
                text = line[2:]
                children = text_to_children(text)
                list_items.append(ParentNode("li", children))
            block_list.append(ParentNode("ul", list_items))
        if type == BlockType.ORDERED_LIST:
            lines = block.split("\n")
            list_items = []
            for line in lines:
                parts = line.split(". ", 1)
                text = parts[1]
                children = text_to_children(text)
                list_items.append(ParentNode("li", children))
            node = ParentNode("ol", list_items)
            block_list.append(node)
    return ParentNode("div", block_list)
