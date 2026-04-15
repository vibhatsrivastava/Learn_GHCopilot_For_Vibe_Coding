# Contributing to GitHub Copilot Training Repository

> **TL;DR**: We welcome contributions! Submit templates, improve docs, share examples, or report issues. Follow the guidelines below.

---

## 🎯 How You Can Contribute

### 1. **Share Templates** 📦
Contribute ready-to-use customization files:
- Instructions for specific languages/frameworks
- Prompts for common development tasks
- Skills for specialized workflows
- Agents for different roles
- Hooks for automation patterns

### 2. **Improve Documentation** 📝
Help make docs clearer and more comprehensive:
- Fix typos or unclear explanations
- Add missing examples
- Improve visual diagrams
- Translate content

### 3. **Add Real-World Examples** 💼
Share complete project setups:
- Full `.github/` customization structures
- Industry-specific patterns
- Team workflow examples

### 4. **Report Issues** 🐛
Found a problem? Let us know:
- Broken links or incorrect syntax
- Missing documentation
- Feature requests

---

## 📋 Contribution Guidelines

### Template Contributions

**Requirements**:
- ✅ Syntax-valid YAML frontmatter
- ✅ Clear, concise description
- ✅ Tested with actual Copilot
- ✅ Includes inline comments explaining purpose
- ✅ Follows naming conventions (lowercase-with-hyphens)

**File Naming**:
- Instructions: `<topic>.instructions.md` (e.g., `python-fastapi.instructions.md`)
- Prompts: `<task>.prompt.md` (e.g., `scaffold-rest-api.prompt.md`)
- Skills: `<capability>/SKILL.md` directory structure
- Agents: `<role>.agent.md` (e.g., `api-tester.agent.md`)
- Hooks: `<purpose>.json` (e.g., `lint-python.json`)

### Documentation Contributions

**Style Guide**:
- Use clear, concise language
- Follow existing structure (What/Why/When/How)
- Include code examples in fenced blocks
- Use relative links for internal navigation
- Add breadcrumbs at top of each page
- Keep line limits: README ≤150, features ≤250

---

## 🚀 Submission Process

### Option 1: GitHub Pull Request (Preferred)

1. **Fork the repository**
   ```bash
   gh repo fork vibhatsrivastava/Learn_GHCopilot_For_Vibe_Coding
   ```

2. **Create a feature branch**
   ```bash
   git checkout -b feature/add-django-instructions
   ```

3. **Make your changes**
   - Add files to appropriate directories
   - Test templates with actual Copilot
   - Update related documentation if needed

4. **Commit with clear message**
   ```bash
   git commit -m "Add Django REST Framework instructions template"
   ```

5. **Push and create PR**
   ```bash
   git push origin feature/add-django-instructions
   ```
   Then open a pull request on GitHub

### Option 2: GitHub Issue

If you're not comfortable with Git:
1. Create a new issue
2. Use template: "Template Contribution" or "Documentation Improvement"
3. Paste your content or describe the change
4. We'll help integrate it

---

## ✅ Review Criteria

Contributions are reviewed for:
- **Quality**: Well-written, clear, tested
- **Accuracy**: Correct syntax, verified behavior
- **Relevance**: Fits repository scope and audience
- **Completeness**: Includes examples and documentation
- **Style**: Follows conventions and formatting

---

## 🏆 Recognition

Contributors are:
- Listed in repository contributors
- Mentioned in release notes
- Credited in documentation (if desired)

---

## 📝 License

By contributing, you agree that your contributions will be licensed under the MIT License.

---

## 💬 Questions?

- **Issues**: [GitHub Issues](https://github.com/vibhatsrivastava/Learn_GHCopilot_For_Vibe_Coding/issues)
- **Discussions**: [GitHub Discussions](https://github.com/vibhatsrivastava/Learn_GHCopilot_For_Vibe_Coding/discussions)

---

**Thank you for helping make this resource better for everyone!** 🙏
