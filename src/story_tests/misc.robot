*** Settings ***
Resource  resource.robot
Suite Setup      Open And Configure Browser
Suite Teardown   Close Browser
Test Setup       Reset Todos

*** Test Cases ***
After adding a misc citation, it is displayed on the front page
    Create Test Misc
    Click  button >> text=Create
    Get Text  body  *=  Example title
    Get Text  body  *=  Example author
    Get Text  body  *=  2026
    Get Text  body  *=  January
    Get Text  body  *=  Example published
    Get Text  body  *=  Example note

After editing a misc citation, it is displayed on the front page
    Create Test Misc
    Click  button >> text=Create
    Click  text=Edit
    Fill Text  [name="key"]  Updated ExampleKey
    Fill Text  [name="author"]  Updated Example author
    Fill Text  [name="title"]  Updated Example title
    Fill Text  [name="month"]  February
    Fill Text  [name="year"]  2025
    Fill Text  [name="howpublished"]  Updated Example published
    Fill Text  [name="note"]  Updated Example note
    Click  button >> text=Save
    Get Text  body  *=  Updated Example title
    Get Text  body  *=  Updated Example author
    Get Text  body  *=  2025
    Get Text  body  *=  February
    Get Text  body  *=  Updated Example published
    Get Text  body  *=  Updated Example note

After deleting a misc citation, it is not displayed on the front page anymore
    Create Test Misc
    Click  button >> text=Create
    Click  text=Delete
    Get Text  body  *=  Do you want to remove the miscellaneous reference?
    Click  input[name="continue"]
    ${page_text}=  Get Text  body
    Should Not Contain  ${page_text}  Example author

*** Keywords ***
Create Test Misc
    Go To  ${HOME_URL}
    Click  text=Create a new miscellaneous reference
    Fill Text  [name="key"]  ExampleKey
    Fill Text  [name="author"]  Example author
    Fill Text  [name="title"]  Example title
    Fill Text  [name="month"]  January
    Fill Text  [name="year"]  2026
    Fill Text  [name="howpublished"]  Example published
    Fill Text  [name="note"]  Example note