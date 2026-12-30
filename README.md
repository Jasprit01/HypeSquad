Discord HypeSquad Changer (Discontinued)

[!WARNING]
This project no longer works. Discord has closed the endpoint used to join or change a HypeSquad house. Both scripts now fail with 405: Method Not Allowed. Please do not enter your account token to try it.

This repository is kept for reference only.

Created by Jasprit Singh Chopra (<@1410852730427277374>)

What happened

Both scripts sent POST /api/v9/hypesquad/online with a house_id. Discord no longer accepts that request. It is not a bug in your setup, and changing the token or house ID will not fix it.

Failed (405): {"message": "405: Method Not Allowed", "code": 0}

Files

File     What it did     Status
hype_squad.py     Changed house from the terminal (token needed)     Not working
hypesquad.js     Changed house from the Discord console     Not working

House IDs (for reference)

house_id     House
1     Bravery
2     Brilliance
3     Balance

Safety

• Never share your Discord token. Anyone who has it can control your account.
• If you have leaked it, change your Discord password immediately.

Author

Created by Jasprit Singh Chopra.

• Discord: <@1410852730427277374>
• Discord server: https://discord.gg/4puuEMfU3m

Developed with the approval of the owner, @wavieo.

License

Released under the MIT License.

Disclaimer

This project is not affiliated with or endorsed by Discord Inc. It used an internal, undocumented part of Discord, and sending requests with a user token is not an officially supported method.