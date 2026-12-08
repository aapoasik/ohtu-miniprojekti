*** Settings ***
Resource  resource.robot
Suite Setup      Open And Configure Browser
Suite Teardown   Close Browser
Test Setup       Reset Todos

*** Test Cases ***
Found result by key
    Create Test Misc
    Click  button >> text=Create
    Go To  ${HOME_URL}/search_citation
    Fill Text  [name="query"]  ExampleKey
    Click  input[type="submit"]
    Get Text  body  *=  Example title

Found result by author
    Create Test Misc
    Click  button >> text=Create
    Go To  ${HOME_URL}/search_citation
    Fill Text  [name="query"]  Example author
    Click  input[type="submit"]
    Get Text  body  *=  Example title

Found result by title
    Create Test Misc
    Click  button >> text=Create
    Go To  ${HOME_URL}/search_citation
    Fill Text  [name="query"]  Example title
    Click  input[type="submit"]
    Get Text  body  *=  Example title

Found result by month
    Create Test Misc
    Click  button >> text=Create
    Go To  ${HOME_URL}/search_citation
    Fill Text  [name="query"]  January
    Click  input[type="submit"]
    Get Text  body  *=  Example title

Found result by year
    Create Test Misc
    Click  button >> text=Create
    Go To  ${HOME_URL}/search_citation
    Fill Text  [name="query"]  2026
    Click  input[type="submit"]
    Get Text  body  *=  Example title

Found result by howpublished
    Create Test Misc
    Click  button >> text=Create
    Go To  ${HOME_URL}/search_citation
    Fill Text  [name="query"]  Example published
    Click  input[type="submit"]
    Get Text  body  *=  Example title

Found result by note
    Create Test Misc
    Click  button >> text=Create
    Go To  ${HOME_URL}/search_citation
    Fill Text  [name="query"]  Example note
    Click  input[type="submit"]
    Get Text  body  *=  Example title

No matching misc citation found
    Go To  ${HOME_URL}/search_citation
    Fill Text  [name="query"]  No citation found
    Click  input[type="submit"]
    ${page_text} =  Get Text  body
    Should Not Contain  ${page_text}  No citation found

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