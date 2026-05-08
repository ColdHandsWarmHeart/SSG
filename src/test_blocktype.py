import unittest
from blocktype import BlockType, block_to_block_type, markdown_to_html_node

class TestExtract(unittest.TestCase):
    def test_btb1(self):
        heading = "###### This is a heading block"
        block = block_to_block_type(heading)

        self.assertEqual(block, BlockType.HEADING)
    
    def test_btb2(self):
        code = "```\nThis is a code block\n```"
        block = block_to_block_type(code)

        self.assertEqual(block, BlockType.CODE)
    
    def test_btb3(self):
        quote = "> im a quote\n> im also a quote\n> hey i think im also a quote\n> bro me too!"
        block = block_to_block_type(quote)

        self.assertEqual(block, BlockType.QUOTE)

    def test_btb4(self):
        unordered = "- first list\n- second entry\n- third entry\n- fourth entry\n- fifth entry\n- sixth entry"
        block = block_to_block_type(unordered)

        self.assertEqual(block, BlockType.UNORDERED_LIST)

    def test_btb5(self):
        ordered = "1. hey,\n2. you're\n3. finally\n4. awake."
        block = block_to_block_type(ordered)

        self.assertEqual(block, BlockType.ORDERED_LIST)
    
    def test_btb6(self):
        paragraph = "This is just some plain text that is boring and stupid and not cool at all tbh."
        block = block_to_block_type(paragraph)

        self.assertEqual(block, BlockType.PARAGRAPH)
    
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
    