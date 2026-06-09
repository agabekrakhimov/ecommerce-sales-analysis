# How to push this project to GitHub

You only need to do steps 1–2 once. Total time: ~2 minutes.

## 1. Create an empty repo on GitHub
- Go to https://github.com/new
- Repository name: `ecommerce-sales-analysis`
- Set it to **Public** (so recruiters can see it)
- Do **NOT** check "Add a README" / .gitignore / license (we already have them)
- Click **Create repository**

GitHub will show you a URL like:
`https://github.com/ogabekrakhimov/ecommerce-sales-analysis.git`

## 2. Push from your computer
Open **Terminal** and run these commands one block at a time.
(Replace `ogabekrakhimov` if your GitHub username is different.)

```bash
# go into the project folder
cd "/Users/ogabekrakhimov/Documents/Claude/Projects/linkedin post/ecommerce-sales-analysis"

# initialize git and make the first commit
git init
git add .
git commit -m "Add end-to-end e-commerce sales analytics pipeline"

# connect to your GitHub repo and push
git branch -M main
git remote add origin https://github.com/ogabekrakhimov/ecommerce-sales-analysis.git
git push -u origin main
```

If git asks you to log in, use your GitHub username and a **Personal Access Token**
(not your password). Create one at: https://github.com/settings/tokens → "Generate new token (classic)" → check the `repo` scope.

## 3. Confirm it worked
Refresh your GitHub repo page. You should see the README rendered with the charts,
the `src/` scripts, and the SQL file. That URL is what you put in your LinkedIn
post and your LinkedIn "Featured" section.

---

### Already have git set up? One-liner after creating the empty repo:
```bash
cd "/Users/ogabekrakhimov/Documents/Claude/Projects/linkedin post/ecommerce-sales-analysis" && git init && git add . && git commit -m "Add end-to-end e-commerce sales analytics pipeline" && git branch -M main && git remote add origin https://github.com/ogabekrakhimov/ecommerce-sales-analysis.git && git push -u origin main
```
