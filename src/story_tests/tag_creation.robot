*** Settings ***
Resource  resource.robot
Suite Setup      Open And Configure Browser
Suite Teardown   Close Browser
Test Setup       Reset Todos

*** Test Cases ***
Create new tag
    Go To  ${HOME_URL}
    Fill Text  [name="name"]  Some tag
    Click  button >> text=Create tag
    Get Text  body  *=  Some tag

Created tag is displayed on the front page
    Go To  ${HOME_URL}
    Fill Text  [name="name"]  Another tag
    Click  button >> text=Create tag
    Get Text  body  *=  Another tag