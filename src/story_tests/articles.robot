*** Settings ***
Resource  resource.robot
Suite Setup      Open And Configure Browser
Suite Teardown   Close Browser
Test Setup       Reset Todos

*** Test Cases ***
After adding an article citation, it is displayed on the front page
    Create Test Article
    Click  button >> text=Create
    Get Text  body  *=  Introduction to Artificial Intelligence
    Get Text  body  *=  John Smith
    Get Text  body  *=  2024
    Get Text  body  *=  Journal of Computer Science
    Get Text  body  *=  February
    Get Text  body  *=  123
    Get Text  body  *=  5--10
    Get Text  body  *=  10.123/abc

After editing an article citation, it is displayed on the front page
    Create Test Article
    Click  button >> text=Create
    Click  text=Edit
    Fill Text  [name="key"]  Updated key
    Fill Text  [name="author"]  Updated author
    Fill Text  [name="title"]  Updated title
    Fill Text  [name="year"]  2025
    Fill Text  [name="journal"]  Updated journal
    Fill Text  [name="month"]  March
    Fill Text  [name="volume"]  345
    Fill Text  [name="pages"]  10--15
    Fill Text  [name="doi"]  10.456/xyz
    Click  button >> text=Save
    Get Text  body  *=  Updated title
    Get Text  body  *=  Updated author
    Get Text  body  *=  2025
    Get Text  body  *=  Updated journal
    Get Text  body  *=  March
    Get Text  body  *=  456
    Get Text  body  *=  10--15
    Get Text  body  *=  10.456/xyz

After deleting an article citation, it is not displayed on the front page anymore
    Create Test Article
    Click  button >> text=Create
    Click  text=Delete
    Get Text  body  *=  Do you want to remove the article reference?
    Click  input[name="continue"]
    ${page_text}=  Get Text  body
    Should Not Contain  ${page_text}  Introduction to Artificial Intelligence


*** Keywords ***
Create Test Article
    Go to  ${HOME_URL}
    Click  text=Create new article reference
    Fill Text  [name="key"]  Smith2024
    Fill Text  [name="author"]  John Smith
    Fill Text  [name="title"]  Introduction to Artificial Intelligence
    Fill Text  [name="year"]  2024
    Fill Text  [name="journal"]  Journal of Computer Science
    Fill Text  [name="month"]  February
    Fill Text  [name="volume"]  123
    Fill Text  [name="pages"]  5--10
    Fill Text  [name="doi"]  10.123/abc