# tree_types

A module that help with identifying the types of objects in a list or dictionary.

# How to use

After installing it with pip install, import in your project and use as follows:

```
from tree_types import TreeTypes

obj = {
    'v1': [1, 2, 3, 4],
    'v2': {
        'v1': 1,
        'v2': 2
    }
}

tt = TreeTypes(obj)
tt.process()

print(tt)
>> <TreeTypes(type=dict[str,list[int]|dict[str,int]])>
```