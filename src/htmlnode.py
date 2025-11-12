class HTMLNode:
    def __init__(self, tag = None, value = None, children = None, props = None) -> None:
        self.tag = tag
        self.value = value
        self.children = children
        self.props: dict|None = props

    def to_html(self):
        if not self.tag:
            if self.value is None:
                raise ValueError("Text node requires a value")
            if not isinstance(self.value, str):
                raise TypeError("Text node value must be a string")
            if self.children:
                raise TypeError("Text node cannot have children")
            return self.value
        else:
            if self.children:
                if not isinstance(self.children, list):
                    raise TypeError("children must be a list")
                inner = ""
                for child in self.children:
                    # optionally: isinstance(child, HTMLNode)
                    inner += child.to_html()
            elif self.value is not None:
                if not isinstance(self.value, str):
                    raise TypeError("element value must be a string")
                inner = self.value
            else:
                inner = ""  # or raise if you require content

            return f"<{self.tag}{self.props_to_html()}>{inner}</{self.tag}>"

    
    def props_to_html(self) -> str:
        result = ""
        if self.props:
            for key, value in self.props.items():
                result += f' {key}="{value}"'
        return result
    
    def __repr__(self) -> str:
        return f"HTMLNode({self.tag}, {self.value}, children: {self.children}, {self.props})"

    def __eq__(self, value) -> bool:
        return (
            self.tag == value.tag
            and self.value == value.value
            and self.children == value.children
            and self.props == value.props
        )