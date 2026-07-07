# Auth flow — trace it in your own words BEFORE coding

1. Register: what happens to the password before it hits the DB, and why is hashing not encryption?
2. Login (POST /auth/token): why form data, not JSON?
3. Server has only a hash — how does verify_password check the entered password?
4. Valid credentials — what goes inside the JWT (sub, exp), and what signs it?
5. Client receives the token — where does it store/send it on the next request?
6. Protected route: write the exact header the token travels in.
7. get_current_user step 1: how does it pull the raw token string out?
8. get_current_user step 2: name TWO ways jwt.decode can fail → what status each returns.
9. get_current_user step 3: token is valid — why still hit the DB before returning the user?
10. The server never stored the token. How can it trust a token it's never seen? (signature + SECRET_KEY)

Paste your finished answers into JOURNEY.md Day 4.
