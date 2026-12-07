*** Settings ***
Resource  resource.robot
Suite Setup      Open And Configure Browser
Suite Teardown   Close Browser
Test Setup       Reset Todos

*** Test Cases ***
Assign a tag for book citation
    Go To  ${HOME_URL}
    Click  text=Create a new book reference
    Fill Text  [name="key"]  Doe2024
    Fill Text  [name="author"]  Jane Doe
    Fill Text  [name="title"]  Introduction to Programming
    Fill Text  [name="year"]  2024
    Fill Text  [name="publisher"]  Example Publishing
    Click  button >> text=Create
    Fill Text  [name="name"]  Example tag
    Click  button >> text=Create tag
    Check Checkbox  input[name="tag_ids"]
    Click  button >> text=Save tags
    Get Text  body  *=  Example tag

Assign a tag for article citation
    Go To  ${HOME_URL}
    Click  text=Create a new article reference
    Fill Text  [name="key"]  Smith2024
    Fill Text  [name="author"]  John Smith
    Fill Text  [name="title"]  Introduction to Artificial Intelligence
    Fill Text  [name="year"]  2024
    Fill Text  [name="journal"]  Journal of Computer Science
    Click  button >> text=Create
    Fill Text  [name="name"]  Another example tag
    Click  button >> text=Create tag
    Check Checkbox  input[name="tag_ids"]
    Click  button >> text=Save tags
    Get Text  body  *=  Another example tag

Assign a tag for misc citation
    Go To  ${HOME_URL}
    Click  text=Create a new miscellaneous reference
    Fill Text  [name="key"]  ExampleKey
    Fill Text  [name="author"]  Example author
    Click  button >> text=Create
    Fill Text  [name="name"]  Some example tag
    Click  button >> text=Create tag
    Check Checkbox  input[name="tag_ids"]
    Click  button >> text=Save tags
    Get Text  body  *=  Some example tag