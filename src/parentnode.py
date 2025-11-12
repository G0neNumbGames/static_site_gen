from src.htmlnode import HTMLNode

class ParentNode(HTMLNode):
    def __init__(self, tag, children, props = None) -> None:
        super().__init__(tag=tag, value=None, children=children, props=props)

    def to_html(self):
        if self.tag == None:
            raise ValueError("invalid HTML: no tag")
        if self.children == None:
            raise ValueError("invalid HTML: no children in parent")
        return f"<{self.tag}{self.props_to_html()}>{self.children_to_html()}</{self.tag}>"
    
    def children_to_html(self):
        result = ""
        for i in self.children or []:
            result += i.to_html()
        return result

    def __repr__(self):
        return f"ParentNode({self.tag}, children: {self.children}, {self.props})"