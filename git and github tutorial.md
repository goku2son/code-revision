git configuration command <br>
1. setting a user name - git config --global user.name "user name" <br>
2. setting user email - git config --global user.email "user email" <br>
3.  check config - git config --list <br>
basic of git and github
4. clone - use to copy the directory from github to local mechine - git clone url <br>
5. status - displays the status of code - git status <br>
6. add - add change or new file in wqorking directory to git stagging area - git add file name or for multiple file git add . <br>
7. commit - confirm the changes in file and save it to git or github - git commit -m "message about change it files" <br>
8. push - upload the changes from your local mechine to github - git push origin main <br>
9. init - add git feature in a folder - git init <br>
directly creating file in local mechine adding it to github <br>
10. for that add a remote link where to your push code or file in github - git remote add origin url <br>
here origin is reference name of url from where to push name can be different and add multiple repo where you push your code <br>
11. to verify or know your repo where to push - git remote -v <br>
branches are part of project like to develop web application in which a branch which deal with frontend other deal with backend of the web app and other user data to database <br>
12.  to check branch - git branch <br>
13. to rename a branch - git branch -M new_name <br>
14. to add default branch where to push - git push -u origin main <br>
branches - it help to create check point from where you can develop a project in 2 line later you can merge both branches <br>
15. to add new branch - git checkout -b branchname <br> 
16. to work on different branch - git checkout branchname <br>
17. to delete new branch - git branch -d branchname (you can't delete the branch on which you are currently working on) <br> 
18. to compare any branch changes with currently working branch - git diff branchwhichisbeingcompared
19. to merge two branches - git branchname
20. to undo changes in add file (undo unstaged changes) - git reset filename
21. 