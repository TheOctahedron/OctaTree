# OctaTree




## Purpose
OctaTree - **CLI tool for developers, that generates beautiful directory trees for documentation and other purposes.**




## Features
- Generate directory trees for documentation (Architecture).
- Toggle the visibility of excluded items.
- Toggle the visibility of arrows.
- Control the arrow indent.




## Requirements
- Python 3.10+
- No external runtime dependencies.




## Installation

**Default**
```Bash
pip install .
```

**Development**
```Bash
pip install -e .
```




## Usage
After installing OctaTree, you can launch it from any terminal using:

```Bash
octatree
```

No need to manually execute main.py.
Example:
```Bash
Enter the path to the project directory 
> C:/Users/octahedron/OctaTree


Show excluded items from the directory tree (.git, __pycache__, ...)? 
[Y/N] N
Disabled.
You can always change the excludes. PATH TO CONFIGS: '~/data/config.json'


Enable arrows (←) to each item in the architectural tree? 
[Y/N] N
Disabled.


OctaTree/
├── .gitignore                     
├── assets/                       
│   ├── pictures/          
│   ├── README.md          
│   └── screenshots/           
├── LICENSE        
├── pyproject.toml            
├── README.md                
├── src/                        
│   └── octatree/                
│       ├── __init__.py           
│       ├── core/                 
│       │   ├── __init__.py        
│       │   ├── generate_tree.py   
│       │   ├── README.md       
│       │   └── validate_path.py  
│       ├── data/                
│       │   ├── __init__.py      
│       │   ├── config.json       
│       │   ├── config_manager.py 
│       │   ├── configure_tree.py 
│       │   └── README.md         
│       └── main.py               
└── tests/                        
    ├── test_generate_tree.py    
    └── test_validate_path.py     
```




## Architecture
```Bash
OctaTree/
├── .gitignore                     ← Git exclusion rules
├── assets/                        ← Project graphic data
│   ├── pictures/                  ← Directory with various graphic data
│   ├── README.md                  ← Documentation for assets
│   └── screenshots/               ← Directory for storing screenshots
├── LICENSE                        ← Project license
├── pyproject.toml                 ← Project metadata and dependencies
├── README.md                      ← Project overview and documentation
├── src/                           ← Src layout
│   └── octatree/                  ← Main directory
│       ├── __init__.py            ← Main package initialization
│       ├── core/                  ← Project logic
│       │   ├── __init__.py        ← Core package initialization
│       │   ├── generate_tree.py   ← Recursive tree generator (branch-based)
│       │   ├── README.md          ← Documentation for core
│       │   └── validate_path.py   ← Path validator (error handling)
│       ├── data/                  ← Configuration and data
│       │   ├── __init__.py        ← Data package initialization
│       │   ├── config.json        ← Config Manager (handles loading and saving of configs)
│       │   ├── config_manager.py  ← Project configuration
│       │   ├── configure_tree.py  ← Handles configuration selection
│       │   └── README.md          ← Documentation and data
│       └── main.py                ← Application entry point
└── tests/                         ← Tests directory
    ├── test_generate_tree.py      ← Tests for generate_tree
    └── test_validate_path.py      ← Tests for validate_path
```




Copyright © 2026 [TheOctahedron](https://github.com/TheOctahedron)
