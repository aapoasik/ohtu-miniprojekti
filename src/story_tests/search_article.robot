*** Settings ***
Resource  resource.robot
Suite Setup      Open And Configure Browser
Suite Teardown   Close Browser
Test Setup       Reset Todos

*** Test Cases ***
Found result by key
    Create Test Article
    Click  button >> text=Create
    Go To  ${HOME_URL}/search_citation
    Fill Text  [name="query"]  Smith2024
    Click  input[type="submit"]
    Get Text  body  *=  Introduction to Artificial Intelligence

Found result by title
    Create Test Article
    Click  button >> text=Create
    Go To  ${HOME_URL}/search_citation
    Fill Text  [name="query"]  Artificial Intelligence
    Click  input[type="submit"]
    Get Text  body  *=  Introduction to Artificial Intelligence

Found result by author
    Create Test Article
    Click  button >> text=Create
    Go To  ${HOME_URL}/search_citation
    Fill Text  [name="query"]  John Smith
    Click  input[type="submit"]
    Get Text  body  *=  John Smith
    Get Text  body  *=  Introduction to Artificial Intelligence

Found result by year
    Create Test Article
    Click  button >> text=Create
    Go To  ${HOME_URL}/search_citation
    Fill Text  [name="query"]  2024
    Click  input[type="submit"]
    Get Text  body  *=  2024
    Get Text  body  *=  Introduction to Artificial Intelligence

Found result by journal
    Create Test Article
    Click  button >> text=Create
    Go To  ${HOME_URL}/search_citation
    Fill Text  [name="query"]  Journal of Computer Science
    Click  input[type="submit"]
    Get Text  body  *=  Journal of Computer Science
    Get Text  body  *=  Introduction to Artificial Intelligence

Found result by pages
    Create Test Article
    Fill Text  [name="pages"]  Page 5
    Click  button >> text=Create
    Go To  ${HOME_URL}/search_citation
    Fill Text  [name="query"]  Page 5
    Click  input[type="submit"]
    Get Text  body  *=  Page 5
    Get Text  body  *=  Introduction to Artificial Intelligence

Found result by volume
    Create Test Article
    Fill Text  [name="volume"]  123
    Click  button >> text=Create
    Go To  ${HOME_URL}/search_citation
    Fill Text  [name="query"]  123
    Click  input[type="submit"]
    Get Text  body  *=  123
    Get Text  body  *=  Introduction to Artificial Intelligence

Found result by month
    Create Test Article
    Fill Text  [name="month"]  January
    Click  button >> text=Create
    Go To  ${HOME_URL}/search_citation
    Fill Text  [name="query"]  January
    Click  input[type="submit"]
    Get Text  body  *=  January
    Get Text  body  *=  Introduction to Artificial Intelligence

Found result by doi
    Create Test Article
    Fill Text  [name="doi"]  10.123/xyz
    Click  button >> text=Create
    Go To  ${HOME_URL}/search_citation
    Fill Text  [name="query"]  10.123/xyz
    Click  input[type="submit"]
    Get Text  body  *=  10.123/xyz
    Get Text  body  *=  Introduction to Artificial Intelligence

No matching article citation found
    Go To  ${HOME_URL}/search_citation
    Fill Text  [name="query"]  No citation found
    Click  input[type="submit"]
    ${page_text} =  Get Text  body
    Should Not Contain  ${page_text}  No citation found

*** Keywords ***
Create Test Article
    Go to  ${HOME_URL}
    Click  text=Create new article reference
    Fill Text  [name="key"]  Smith2024
    Fill Text  [name="author"]  John Smith
    Fill Text  [name="title"]  Introduction to Artificial Intelligence
    Fill Text  [name="year"]  2024
    Fill Text  [name="journal"]  Journal of Computer Science