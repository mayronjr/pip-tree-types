from __future__ import annotations
from typing import Any


class TreeTypes:
    
    obj_to_analyse: Any
    type: Any = None
    children: list[tuple[TreeTypes|None, TreeTypes|None]] = []
    
    def __init__(self, obj: Any) -> None:
        self.obj_to_analyse = obj
        self.children = []
    
    def __repr__(self):
        if self.type:
            return f"<TreeTypes(type={self.as_type()})>"
        return f"<TreeTypes(status=NOT_PROCESSED)>"
    
    def as_type(self):
        type_text = f"{self.type}"
        if len(self.children) > 0:
            type_text += '['
            key_type, value_type = zip(*self.children)
            if any(key_type):
                key_type = {kt.as_type() for kt in key_type}
                type_text += '|'.join(key_type) + ','
            value_type = {vt.as_type() for vt in value_type}
            type_text += '|'.join(value_type) + ']'
        return type_text
    
    def process(self):
        obj = self.obj_to_analyse
        self.type = type(obj).__name__
        if isinstance(obj, dict):
            for k, v in obj.items():
                kt = TreeTypes(k)
                kt.process()
                vt = TreeTypes(v)
                vt.process()
                self.children.append((kt, vt))
        elif isinstance(obj, list) or isinstance(obj, set):
            for v in obj:
                vt = TreeTypes(v)
                vt.process()
                self.children.append((None, vt))
