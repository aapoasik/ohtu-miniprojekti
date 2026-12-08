*** Settings ***
Resource  resource.robot
Suite Setup      Open And Configure Browser
Suite Teardown   Close Browser
Test Setup       Reset Todos

*** Test Cases ***
Found result by key
    Create Test Book
    Click  button >> text=Create
    Go To  ${HOME_URL}/search_citation
    Fill Text  [name="query"]  Doe2024
    Click  input[type="submit"]
    Get Text  body  *=  Introduction to Programming

Found result by title
    Create Test Book
    Click  button >> text=Create
    Go To  ${HOME_URL}/search_citation
    Fill Text  [name="query"]  Programming
    Click  input[type="submit"]
    Get Text  body  *=  Introduction to Programming

Found result by author
    Create Test Book
    Click  button >> text=Create
    Go To  ${HOME_URL}/search_citation
    Fill Text  [name="query"]  Jane Doe
    Click  input[type="submit"]
    Get Text  body  *=  Jane Doe
    Get Text  body  *=  Introduction to Programming

Found result by year
    Create Test Book
    Click  button >> text=Create
    Go To  ${HOME_URL}/search_citation
    Fill Text  [name="query"]  2024
    Click  input[type="submit"]
    Get Text  body  *=  2024
    Get Text  body  *=  Introduction to Programming

Found result by publisher
    Create Test Book
    Click  button >> text=Create
    Go To  ${HOME_URL}/search_citation
    Fill Text  [name="query"]  Example Publishing
    Click  input[type="submit"]
    Get Text  body  *=  Example Publishing
    Get Text  body  *=  Introduction to Programming

Found result by address
    Create Test Book
    Fill Text  [name="address"]  Example Address
    Click  button >> text=Create
    Go To  ${HOME_URL}/search_citation
    Fill Text  [name="query"]  Example Address
    Click  input[type="submit"]
    Get Text  body  *=  Example Address
    Get Text  body  *=  Introduction to Programming

No matching book citation found
    Go To  ${HOME_URL}/search_citation
    Fill Text  [name="query"]  No citation found
    Click  input[type="submit"]
    ${page_text} =  Get Text  body
    Should Not Contain  ${page_text}  No citation found

*** Keywords ***
Create Test Book
    Go To  ${HOME_URL}
    Click  text=Create new book reference
    Fill Text  [name="key"]  Doe2024
    Fill Text  [name="author"]  Jane Doe
    Fill Text  [name="title"]  Introduction to Programming
    Fill Text  [name="year"]  2024
    Fill Text  [name="publisher"]  Example Publishing