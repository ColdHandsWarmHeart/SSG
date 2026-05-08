import re
from textnode import TextNode, TextType
from delimiter import split_nodes_delimiter

def extract_markdown_images(text):
    matches = re.findall(r"!\[([^\[\]]*)\]\(([^\(\)]*)\)", text)
    return matches

def extract_markdown_links(text):
    matches = re.findall(r"(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)", text)
    return matches

def split_nodes_image(old_nodes):
    result = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            result.append(node)
            continue
        remaining_text = node.text
        images = extract_markdown_images(remaining_text)
        for alt, url in images:
            delimiter = f"![{alt}]({url})"
            parts = remaining_text.split(delimiter, 1)
            if parts[0] != "":
                result.append(TextNode(parts[0], TextType.TEXT))
            result.append(TextNode(alt, TextType.IMAGE, url))
            remaining_text = parts[1]
        if remaining_text != "":
            result.append(TextNode(remaining_text, TextType.TEXT))
    return result

def split_nodes_link(old_nodes):
    result = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            result.append(node)
            continue
        remaining_text = node.text
        links = extract_markdown_links(remaining_text)
        for alt, url in links:
            delimiter = f"[{alt}]({url})"
            parts = remaining_text.split(delimiter, 1)
            if parts[0] != "":
                result.append(TextNode(parts[0], TextType.TEXT))
            result.append(TextNode(alt, TextType.LINK, url))
            remaining_text = parts[1]
        if remaining_text != "":
            result.append(TextNode(remaining_text, TextType.TEXT))
    return result

def text_to_textnodes(text):
    starting_text = [TextNode(text, TextType.TEXT)]
    split1 = split_nodes_delimiter(starting_text, "`", TextType.CODE)
    split2 = split_nodes_delimiter(split1, "**", TextType.BOLD)
    split3 = split_nodes_delimiter(split2, "_", TextType.ITALIC)
    result1 = split_nodes_image(split3)
    final = split_nodes_link(result1)
    return final

def extract_title(markdown):
    if "#" not in markdown:
        raise Exception("No h1 header.")
    first = markdown.lstrip("# ")
    second = first.rstrip()
    return second