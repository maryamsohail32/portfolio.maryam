# Portfolio documentation

Start here when changing the site. Each guide covers one job, so a small
content edit does not need the deployment notes and a deploy does not need
the chatbot test report.

| Guide | Use it when |
| --- | --- |
| [Content update checklist](CONTENT-UPDATE-CHECKLIST.md) | Editing page copy, metadata, projects, or the CV, so every surface stays consistent. |
| [Deployment](DEPLOYMENT.md) | Publishing the static site or debugging a stale cached page. |
| [Accessibility checklist](accessibility-checklist.md) | Checking keyboard navigation, structure, and visuals before a release. |
| [Chatbot adversarial test](chatbot-adversarial-test.md) | Reviewing how the "Ask about Maryam" assistant handled hostile or off-topic prompts. |

## Suggested order for a release

1. Make the content change and work through the content update checklist.
2. Run the accessibility checklist on the changed pages.
3. If the assistant's knowledge or prompts changed, re-check the adversarial
   cases before publishing.
4. Deploy using the deployment guide, then verify the live page is not stale.
