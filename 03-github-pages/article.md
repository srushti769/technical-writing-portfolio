# How to Host a Website for Free with GitHub Pages

Do you want a website of your own, but do not want to pay for hosting? GitHub Pages lets you publish a website for free, straight from a GitHub repository.

In this tutorial, you will build a simple personal web page and put it online at your own address. It takes about 15 minutes, and you do not need any web design experience.

## What You Will Learn

By the end of this tutorial, you will know how to:

- Create a repository that GitHub Pages can publish
- Add a web page to it
- Check that publishing is turned on
- Open your live website
- Update the page after it is published

## What Is GitHub Pages?

GitHub Pages is a free service that turns the files in a GitHub repository into a website. It works best for **static sites**. A static site shows the same pages to every visitor, such as a portfolio, a blog, or project documentation.

GitHub Pages is free for public repositories on a GitHub Free account. Anyone with the link can open your site.

Two terms appear in this tutorial:

- **Repository:** a folder on GitHub that stores your project files.
- **HTML:** the language that describes what appears on a web page.

## Prerequisites

Before you start, make sure you have:

- A free GitHub account
- A web browser
- About 15 minutes

You do not need to install anything. Everything in this tutorial happens in your browser.

## Step 1: Create the Repository

Your repository name decides your website address. If you name it `username.github.io`, GitHub publishes it at `https://username.github.io`. Replace `username` with your own GitHub username. For example, my username is `srushti769`, so my repository is named `srushti769.github.io`.

1. Sign in to GitHub.
2. Click the **+** icon at the top right, then click **New repository**.
3. In **Repository name**, type `username.github.io`, using your own username.
4. Choose **Public**.
5. Turn on **Add a README file**.
6. Click **Create repository**.

![The new repository form with the name filled in](images/01-create-repository.png)

The name must match your username exactly. If it does not, your site will not appear at the address you expect.

## Step 2: Add Your Web Page

Your home page must be a file named `index.html`. Web servers look for this name first.

1. On your repository page, click **Add file**, then **Create new file**.
2. In the file name box, type `index.html`.
3. Paste this code into the large text area:

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Srushti Kothiya | Technical Writer</title>
  <style>
    body {
      font-family: Arial, sans-serif;
      max-width: 650px;
      margin: 60px auto;
      padding: 0 20px;
      line-height: 1.6;
      color: #222;
    }
    h1 { margin-bottom: 0; }
    .subtitle { color: #555; margin-top: 4px; }
    a { color: #1a56db; }
  </style>
</head>
<body>
  <h1>Srushti Kothiya</h1>
  <p class="subtitle">Aspiring technical content writer</p>

  <p>I write beginner-friendly tutorials on Python, APIs, and developer tools, using real commands and screenshots from my own tests.</p>

  <h2>My articles</h2>
  <ul>
    <li><a href="https://srushtikothiya.hashnode.dev/how-to-create-and-use-a-python-virtual-environment-windows">How to Create and Use a Python Virtual Environment on Windows</a></li>
    <li><a href="https://srushtikothiya.hashnode.dev/what-is-an-api-a-beginner-s-guide-with-a-python-example">What Is an API? A Beginner's Guide with a Python Example</a></li>
  </ul>

  <h2>Find me online</h2>
  <ul>
    <li><a href="https://github.com/srushti769">GitHub</a></li>
    <li><a href="https://www.linkedin.com/in/srushti-kothiya-3a2748422/">LinkedIn</a></li>
    <li><a href="https://srushtikothiya.hashnode.dev">Blog</a></li>
  </ul>
</body>
</html>
```

Replace my name, bio, and links with your own. This page will be public, so do not add private details such as a phone number.

![Creating index.html in the GitHub editor](images/02-create-index-html.png)

4. Click **Commit changes**, then click **Commit changes** again in the pop-up.

A **commit** saves your change to the repository.

### How the code works

- `<title>` sets the text shown on the browser tab.
- `<style>` holds the CSS, which controls fonts, spacing, and colors.
- `<h1>` and `<h2>` are headings. `<p>` is a paragraph.
- `<ul>` and `<li>` make a bulleted list.
- `<a href="...">` makes a clickable link.

## Step 3: Check the Pages Settings

GitHub may turn on publishing for you when you add your first page. Check that the settings are correct.

1. In your repository, click the **Settings** tab. If you cannot see it, open the **...** menu next to the tabs.
2. In the left sidebar, under **Code and automation**, click **Pages**.
3. Under **Build and deployment**, check the **Source** setting. It should say **Deploy from a branch**.
4. Under **Branch**, choose **main** and **/ (root)**. If the branch says **None**, choose **main**, keep **/ (root)**, and click **Save**.

![The Pages settings showing main and root selected](images/03-pages-settings.png)

This tells GitHub to publish the files in the main branch of your repository.

## Step 4: Wait for Your Site to Go Live

Stay on the **Pages** screen and refresh it. When publishing finishes, a message appears at the top with your address.

![The banner showing the site is live](images/04-site-is-live.png)

In my test, the site was live in 1 to 2 minutes. GitHub says it can take up to 10 minutes, so be patient if yours takes longer.

## Step 5: Visit Your Live Website

Open a new browser tab and go to your address:

```
https://username.github.io
```

Use your own username. You should see the page you created, with your name, your text, and your links. Click each link to check that it works.

![The live website in a browser](images/05-live-website.png)

Your website is now online, and anyone in the world can open it.

## Step 6: Update Your Page

Changing a published page takes only a few steps.

1. In your repository, click `index.html`.
2. Click the **pencil icon** to edit the file.
3. Change some text. For example, change the subtitle line to:

```html
<p class="subtitle">Aspiring technical content writer | Python and APIs</p>
```

4. Click **Commit changes**, then **Commit changes** again.
5. Wait one or two minutes, then refresh your site. Press **Ctrl + F5** to force the browser to load the newest version.

![The live website after the update](images/06-updated-site.png)

My update appeared in 1 to 2 minutes. Each time you commit a change, GitHub publishes the new version.

## Troubleshooting

### You see a 404 page

**What it means:** GitHub cannot find the page you asked for.

**Fix:** Check these three things:

1. The file is named exactly `index.html`, in lowercase, with no extra spaces.
2. The file is in the top level of the repository, not inside a folder.
3. The Pages settings point to the **main** branch and **/ (root)**.

If all three are correct, wait a few more minutes and refresh.

### Your site shows the README instead of your page

**What it means:** GitHub cannot find a correctly named `index.html`.

**Fix:** Check the spelling of the file name. `Index.html` and `index.htm` will not work.

### Your changes do not appear

**What it means:** Your browser may be showing an older saved copy of the page.

**Fix:** Wait two minutes, then press **Ctrl + F5**. You can also open the site in a private window.

### You cannot find the Pages setting

**What it means:** The repository may be private.

**Fix:** On a free GitHub account, GitHub Pages works only with public repositories. Check the repository visibility in **Settings**.

## Summary

You learned how to:

1. Create a repository named `username.github.io`
2. Add an `index.html` file
3. Check the Pages settings
4. Open your live website
5. Update the page by committing a change

A free website is a good way to show your work to the world. You can add more pages, change the colors, or add your own projects.

## Next Steps

Try adding a second page, such as `about.html`, and link to it from your home page. You can also learn more CSS to change the colors and fonts. If you want a more advanced setup, GitHub Pages also supports custom domains.