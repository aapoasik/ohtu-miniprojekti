*** Settings ***
Resource  resource.robot
Suite Setup      Open And Configure Browser
Suite Teardown   Close Browser
Test Setup       Reset Todos

*** Test Cases ***
Found results for both articles and books
    Create Test Book
    Click  button >> text=Create
    Create Test Article
    Click  button >> text=Create
    Go To  ${HOME_URL}/search_citation
    Fill Text  [name="query"]  Introduction
    Click  input[type="submit"]
    Get Text  body  *=  Introduction to Programming
    Get Text  body  *=  Introduction to Artificial Intelligence

*** Keywords ***
Create Test Book
    Go To  ${HOME_URL}
    Click  text=Create new book citation
    Fill Text  [name="key"]  Doe2024
    Fill Text  [name="author"]  Jane Doe
    Fill Text  [name="title"]  Introduction to Programming
    Fill Text  [name="year"]  2024
    Fill Text  [name="publisher"]  Example Publishing

Create Test Article
    Go to  ${HOME_URL}
    Click  text=Create new article citation
    Fill Text  [name="key"]  Smith2024
    Fill Text  [name="author"]  John Smith
    Fill Text  [name="title"]  Introduction to Artificial Intelligence
    Fill Text  [name="year"]  2024
    Fill Text  [name="journal"]  Journal of Computer Science