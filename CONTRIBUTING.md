# Contributing to Epiwatch

Thank you for contributing to Epiwatch! We welcome contributions from developers, designers, testers, and documentation contributors.

## Prerequisites

Before getting started, ensure you have:

* Node.js (v18 or below recommended)
* Git installed
* A GitHub account
* A code editor such as VS Code

---

# Local Setup

## 1. Fork the Repository

Click the **Fork** button on the top-right of the repository page.

## 2. Clone Your Fork

```bash
git clone https://github.com/YOUR-USERNAME/Epiwatch-.git
cd Epiwatch-
```

## 3. Install Dependencies

```bash
npm install
```

## 4. Configure Environment Variables

Create a `.env` file in the root directory and add the required environment variables.

Example:

```env
VITE_API_URL=your_api_url
```

## 5. Run the Development Server

```bash
npm run dev
```

The application should now run locally.

---

# Branch Naming Convention

Use meaningful branch names:

* Bug fixes:

  ```bash
  fix/issue-name
  ```

* Features:

  ```bash
  feat/feature-name
  ```

* Documentation:

  ```bash
  docs/update-readme
  ```

---

# Commit Message Convention

Please use clear commit messages.

Examples:

```bash
fix: resolve login issue
feat: add analytics dashboard
docs: add contributing guidelines
```

---

# Pull Request Checklist

Before submitting your PR, ensure that:

* [ ] The project runs locally
* [ ] No console errors are present
* [ ] Code follows project structure
* [ ] Branch naming convention is followed
* [ ] Issue is linked in the PR description
* [ ] Changes are tested properly

---

# Contribution Tips

* Keep PRs focused and small
* Write clean and readable code
* Add comments where necessary
* Update documentation when required

---

# Need Help?

Join the GSSoC Discord community and connect through the Epiwatch project channel to reach mentors and maintainers.

Happy Contributing!
