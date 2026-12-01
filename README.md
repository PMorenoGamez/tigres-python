# How to Git

## Setup
`Ctrl + ñ` to open a new console window

`git config --global user.name <your-name>` to set your name  
`git config --global user.email <your-email JohnDeere>` to set your email  
This will add your name as author to your commits  
To validate your credentials `git config --global -l`

## Editing code

1. **Create or switch to the right branch**
    - `git branch` Shows existing branches.
        - Active branch will be highlighted
    - `git switch <branch-name>` Switches to an existing branch
    - `git switch -c <branch-name>` **Creates** and switches to a new branch
1. **Make your changes**
    - Edit your code as usual.
1. **Stage your changed files**
    - `git add <file-name>`
    - Marks the file as ready for commit
1. **Commit your changes**
    - `git commit -m "<Title> [<new-line> <Message>]"`
    - Make your changes effective to the current branch.
    - First line will be the title
    - Message body is optional and can be multiple lines long, as long as you don't write the closing quotes ( **"** ).
    - Message supports markdown [^1].
1. **[Optional] Pull remote changes** 
    - Use if others made changes to the same branch
    - `git fetch` then `git status` to see if there were changes
    - `git pull` applies those changes to your files without losing your work :D
1. **Push your changes**
    - `git push [-u origin <branch-name>]` pushes (checks-in) your changes to GitHub for others to see.
    - Only needs `-u origin <branch-name>` for the first push of a new branch.
    - The next times you can just `git push`
1. **Repeat 2-6 as needed**
    - You can commit multiple times before pushing, and push multiple times before merging your changes to the `main` branch
1. **Create a Pull request:**
    - Once your changes are ready to be merged to `main`, go to GitHub and create a pull request.
    - Make sure to assign a reviewer.
1. **Delete local branch.**
    - **ONLY** when your branch is merged and you are sure you won't work on it any more
    - First, delete the merged branch in GitHub
    - Then, run `git branch -d <branch-name>` to delete the stale branch from your PC.

>[!Note]
>If the `main` branch changed and you want to incorporate the changes to your branch, you can:
>
>- Use `git pull origin main` to merge the remote changes to your branch
>   - This will **not** update your local `main` branch.
>- Or `git rebase main` to "transplant" your changes to the latest version of `main`.
>   - Make sure to `git pull` on main before rebasing to get the latest changes
>
>If unsure which option to use, ask Pedro. And make him update the readme.

[^1]: Follow [This Guide](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax) if you want to make prettier commits or changes to this document
