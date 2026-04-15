# Prerequisites

> **TL;DR**: You need VS Code with GitHub Copilot extension and an active subscription. Enable chat customization settings to get started.

[Home](../../README.md) > [Getting Started](README.md) > Prerequisites

---

## ✅ Required

### 1. Visual Studio Code
- **Version**: VS Code 1.85 or later (recommended: latest stable)
- **Download**: [code.visualstudio.com](https://code.visualstudio.com/)

### 2. GitHub Copilot Subscription
- **Individual**: GitHub Copilot Individual subscription
- **Business**: GitHub Copilot Business or Enterprise license
- **Check Status**: Settings → Extensions → GitHub Copilot

### 3. GitHub Copilot Extension
- **Extension**: `GitHub.copilot` (usually auto-installed with subscription)
- **Chat Extension**: `GitHub.copilot-chat` (required for customizations)
- **Install**: Extensions view (Ctrl+Shift+X) → Search "GitHub Copilot"

---

## ⚙️ Configuration

### Enable Chat Customizations

Add to your VS Code `settings.json`:

```json
{
  "chat.useCustomizationsInParentRepositories": true,
  "github.copilot.chat.organizationCustomAgents.enabled": true
}
```

**How to open settings.json**:
1. Press `Ctrl+Shift+P` (Cmd+Shift+P on Mac)
2. Type "Preferences: Open User Settings (JSON)"
3. Add the settings above

---

## 🔍 Verification Steps

### 1. Check Copilot Status
```
1. Open VS Code
2. Look for Copilot icon in status bar (bottom right)
3. Click icon → Ensure "Copilot: Active"
```

### 2. Verify Chat Access
```
1. Press Ctrl+I (Cmd+I on Mac) or click Chat icon
2. Type a simple request: "@workspace what files are in this project?"
3. Ensure Copilot responds
```

### 3. Test Customization Features
```
1. In Chat, type: /init
2. Copilot should offer to generate workspace instructions
3. This confirms customization features are enabled
```

---

## 🛠️ Optional (Recommended)

### For Organization/Team Use
- **GitHub Organization Settings**: Enable Copilot for your org
- **Repository Access**: Grant Copilot access to relevant repos

### For Monorepo Workflows
```json
{
  "chat.useCustomizationsInParentRepositories": true
}
```

### For Better Diagnostics
Enable diagnostics view to troubleshoot customizations:
1. Right-click Chat view → Diagnostics
2. View loaded customization files and errors

---

## 📁 Recommended File Locations

Customization files work in these locations:

| Scope | Location | When to Use |
|-------|----------|-------------|
| **Workspace** | `.github/` (committed) | Team-shared customizations |
| **User Profile** | `~/.copilot/` | Personal preferences |
| **Claude Compatible** | `.claude/` (committed) | If using Claude-compatible tools |

---

## 🚨 Troubleshooting

### Copilot Not Responding
- Verify internet connection
- Check Copilot subscription status
- Restart VS Code

### Customizations Not Loading
- Ensure files are in correct locations (`.github/`, not `.git/`)
- Check YAML frontmatter syntax
- Use Diagnostics view (right-click Chat) to see errors

### Permission Issues
- Trust workspace when prompted
- Enable parent repository discovery for monorepos

---

## ✓ Checklist

Before proceeding, ensure:
- [ ] VS Code 1.85+ installed
- [ ] GitHub Copilot extension active
- [ ] GitHub Copilot Chat extension installed
- [ ] Active Copilot subscription confirmed
- [ ] Chat customization settings enabled
- [ ] `/init` command works in Chat

---

## 🔗 See Also

- [What are Customizations?](what-are-customizations.md) - Overview of customization types
- [Choosing the Right Tool](decision-tree.md) - Decision guide
- [Troubleshooting Guide](../reference/troubleshooting.md) - Common issues

**Next**: [Choosing the Right Tool](decision-tree.md) →
