# Manual Test Cases: Login Page

**Application under test:** https://the-internet.herokuapp.com/login
**Valid credentials:** username `tomsmith`, password `SuperSecretPassword!`

| ID | Title | Steps | Expected result | Automated |
|----|-------|-------|-----------------|-----------|
| TC-01 | Login with valid credentials | 1. Open the login page. 2. Enter valid username and password. 3. Click Login. | User is redirected to the secure area, message "You logged into a secure area!" is shown | Yes |
| TC-02 | Login with wrong password | 1. Enter valid username. 2. Enter wrong password. 3. Click Login. | Error "Your password is invalid!" is shown, user stays on the login page | Yes |
| TC-03 | Login with wrong username | 1. Enter unknown username. 2. Enter valid password. 3. Click Login. | Error "Your username is invalid!" is shown | Yes |
| TC-04 | Submit empty form | 1. Leave both fields empty. 2. Click Login. | Error "Your username is invalid!" is shown | Yes |
| TC-05 | Logout | 1. Log in with valid credentials. 2. Click Logout. | User returns to the login page, message "You logged out of the secure area!" is shown | Yes |
| TC-06 | Username is case-sensitive | 1. Enter "TomSmith". 2. Enter valid password. 3. Click Login. | Error "Your username is invalid!" | No |
| TC-07 | Password is case-sensitive | 1. Enter valid username. 2. Enter "supersecretpassword!". 3. Click Login. | Error "Your password is invalid!" | No |
| TC-08 | Password field masks input | 1. Type any text in the password field. | Characters are displayed as dots, not plain text | No |
| TC-09 | Username with leading/trailing spaces | 1. Enter " tomsmith " as username. 2. Enter valid password. 3. Click Login. | Behavior is consistent: either login fails with an error or spaces are trimmed | No |
| TC-10 | Only username filled | 1. Enter valid username. 2. Leave password empty. 3. Click Login. | Error "Your password is invalid!" | No |
| TC-11 | Only password filled | 1. Leave username empty. 2. Enter valid password. 3. Click Login. | Error "Your username is invalid!" | No |
| TC-12 | Very long input | 1. Enter 500 characters in both fields. 2. Click Login. | Error is shown, page does not crash or break layout | No |
| TC-13 | Special characters and SQL-like input | 1. Enter `' OR '1'='1` in both fields. 2. Click Login. | Login is rejected, no server error | No |
| TC-14 | Secure area is not accessible without login | 1. Open https://the-internet.herokuapp.com/secure directly without logging in. | User is redirected to the login page with an error message | No |
| TC-15 | Flash message can be closed | 1. Trigger any error. 2. Click the "x" on the message. | Message disappears | No |
