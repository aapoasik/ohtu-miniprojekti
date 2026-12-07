*** Settings ***
Resource  resource.robot
Suite Setup      Open And Configure Browser
Suite Teardown   Close Browser
Test Setup       Reset Todos

*** Test Cases ***
Found results for articles, books and misc
    Create Test Book
    Click  button >> text=Create
    Create Test Article
    Click  button >> text=Create
    Create Test Misc
    Click  button >> text=Create
    Go To  ${HOME_URL}/search_citation
    Fill Text  [name="query"]  Introduction
    Click  input[type="submit"]
    Get Text  body  *=  Introduction to Programming
    Get Text  body  *=  Introduction to Artificial Intelligence
    Get Text  body  *=  Introduction to Database

*** Keywords ***
Create Test Book
    Go To  ${HOME_URL}
    Click  text=Create a new book reference
    Fill Text  [name="key"]  Doe2024
    Fill Text  [name="author"]  Jane Doe
    Fill Text  [name="title"]  Introduction to Programming
    Fill Text  [name="year"]  2024
    Fill Text  [name="publisher"]  Example Publishing

Create Test Article
    Go to  ${HOME_URL}
    Click  text=Create a new article reference
    Fill Text  [name="key"]  Smith2024
    Fill Text  [name="author"]  John Smith
    Fill Text  [name="title"]  Introduction to Artificial Intelligence
    Fill Text  [name="year"]  2024
    Fill Text  [name="journal"]  Journal of Computer Science

Create Test Misc
    Go To  ${HOME_URL}
    Click  text=Create a new miscellaneous reference
    Fill Text  [name="key"]  ExampleKey
    Fill Text  [name="author"]  Example author
    Fill Text  [name="title"]  Introduction to Database
    Fill Text  [name="month"]  January
    Fill Text  [name="year"]  2026
    Fill Text  [name="howpublished"]  Example published
    Fill Text  [name="note"]  Example note