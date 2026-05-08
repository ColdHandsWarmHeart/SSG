from textnode import TextNode, TextType

def split_nodes_delimiter(old_nodes, delimiter, text_type):
    result = []
    for node in old_nodes:
        if node.text_type is not TextType.TEXT:
            result.append(node)
            continue

        split_node = node.text.split(delimiter)

        if len(split_node) % 2 == 0:
            raise Exception("invalid Markdown syntax")
        
        for i in range(len(split_node)):
            if split_node[i] == "":
                continue
            
            if i % 2 == 0:
                result.append(TextNode(split_node[i], TextType.TEXT))

            else:
                result.append(TextNode(split_node[i], text_type))
    
    return result