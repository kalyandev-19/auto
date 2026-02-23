git clone https://github.com/kalyandev-19/auto.git
cd auto
add your changes
 
Flow to push your changes to github repo
   check your changes in staging area or not (git status) --> add changes to staging area --> commit changes to local repository --> push changes to remote repository

1) first add your changes to staging area --> git add .  (. refers to current folder)
2) then commit your changes --> git commit -m"message"
3) git push or git push -u origin branchname or git push --upstream origin branchname

git branch --> it will give list of local repository branches
git branch -r --> it will give list of remote branches
git branch -a --> it will give list of remote and local branches
git checkoout branchname --> to switch from one branch to another