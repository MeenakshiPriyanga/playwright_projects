import pytest

@pytest.mark.smoke

@pytest.mark.parametrize(

    "username,password",

    [

        ("standard_user","secret_sauce"),

        ("locked_out_user","secret_sauce")

    ]

)
def test_login(

        login_page,

        username,

        password

):

    login_page.open()

    login_page.login(

        username,

        password

    )