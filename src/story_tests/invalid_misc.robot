*** Settings ***
Resource  resource.robot
Suite Setup      Open And Configure Browser
Suite Teardown   Close Browser
Test Setup       Reset Todos

*** Test Cases ***
Adding a misc citation without a key or author is not allowed
    Go To  ${HOME_URL}
    Click  text=Create a new miscellaneous reference
    Fill Text  [name="title"]  Example title
    Fill Text  [name="month"]  January
    Fill Text  [name="year"]  2026
    Fill Text  [name="howpublished"]  Example published
    Fill Text  [name="note"]  Example note
    Click  button >> text=Create
    Get Text  body  *=  Enter a key or author

Adding a misc citation with only a key is allowed
    Go To  ${HOME_URL}
    Click  text=Create a new miscellaneous reference
    Fill Text  [name="key"]  ExampleKey
    Click  button >> text=Create
    Get Url  ==  ${HOME_URL}/

Adding a misc citation with only author is allowed
    Go To  ${HOME_URL}
    Click  text=Create a new miscellaneous reference
    Fill Text  [name="author"]  Example author
    Click  button >> text=Create
    Get Text  body  *=  Example author

Adding a misc with an invalid month is not allowed
    Go To  ${HOME_URL}
    Click  text=Create a new miscellaneous reference
    Fill Text  [name="key"]  ExampleKey
    Fill Text  [name="author"]  Example author
    Fill Text  [name="month"]  InvalidMonth
    Click  button >> text=Create
    Get Text  body  *=  Invalid month