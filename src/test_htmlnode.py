import unittest

from htmlnode import HTMLNode, LeafNode, ParentNode


class TestHTMLNode(unittest.TestCase):
    def test1(self):
        node = HTMLNode(props=None)
        self.assertEqual(node.props_to_html(),  "")

    def test2(self):
        node = HTMLNode(props={})
        self.assertEqual(node.props_to_html(), "")

    def test3(self):
        node = HTMLNode(props={"href": "https://example.com"}) 
        self.assertEqual(node.props_to_html(), ' href="https://example.com"')
    
    def test4(self):
        node = LeafNode("p", "This is a text")
        self.assertEqual(node.to_html(), "<p>This is a text</p>")
    
    def test5(self):
        node = LeafNode(None, "Tag is none")
        self.assertEqual(node.to_html(), "Tag is none")

    def test6(self):
        node = LeafNode("a", None)
        with self.assertRaises(ValueError):
            node.to_html()
    
    def test7(self):
        node = LeafNode("p", "This is a sample text", {"href": "https://example.com"})
        self.assertEqual(node.to_html(), '<p href="https://example.com">This is a sample text</p>')
    
    def test_to_html_with_children(self):
        child_node = LeafNode("span", "child")
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(parent_node.to_html(), "<div><span>child</span></div>")

    def test_to_html_with_grandchildren(self):
        grandchild_node = LeafNode("b", "grandchild")
        child_node = ParentNode("span", [grandchild_node])
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(
            parent_node.to_html(),
            "<div><span><b>grandchild</b></span></div>",
        )

if __name__ == "__main__":
    unittest.main()
