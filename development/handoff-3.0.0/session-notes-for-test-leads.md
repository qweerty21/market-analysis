# Session notes
- The skill is installed in the folder you were given. Follow it as if it had been triggered in a normal chat with this user.
- Your working folder is given to you. Put every file there. The finished page is `report.html` in that folder: that is the delivery. Don't publish it, message anyone, or touch other folders under /home/user, /mnt or memory.
- Tools: WebSearch and WebFetch (load them with ToolSearch), Bash, Read, Write, Edit. Connected market data tools can be loaded with ToolSearch if you want them. Chromium with Playwright is installed (`require('playwright')`) for looking at the page.
- Page opens share an hourly limit with other work, so keep to the budget the skill gives.
- This session can't start subagents directly. When the skill tells you to give something to a subagent, write the exact prompt for it to `prompt-<name>.md` in the working folder (`prompt-challenge.md`, `prompt-review.md`, or `brief-<part>.md` for helpers), save what the next step needs to know in `lead-notes.md` (you will continue from the files alone), and stop. It is then run for you and you are called again. Its reply is in `reply-<name>.md` or in the file the skill names.
