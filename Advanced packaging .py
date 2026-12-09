# pyproject.toml
# it can hold the project details , dependies , and settings for the tools such as formaters and test runners 

["build system"]
requires=["setup tools>=68"]
build_backend="setup tools .build_meta"
["project"]
name="greeting tool"
version="0.1.0"
description="A simple greeting package "
dependies = []

# BUILDING A PACKAGE 
# Building creates the files that can be installed or shared ! 

# INSTALLING PACKAGING 
# It is the process of downloading a packaged library or tool and placing its files into our python environment , so we can import and use its code in our own projects 