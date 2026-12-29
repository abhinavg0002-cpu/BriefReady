# BriefReady | Round 2 demo

## Before judging

Start the server and create a test account. Use an anonymised request. Click Lights on before signing in. Select your preferred theme. Verify the optional providers before claiming they work. For an offline demo install dependencies in advance and start with the command in README.

## Two-minute walkthrough

1. **Show the problem.** A customer wants a website and mentions payments as a possibility. Estimating payments as agreed work would inflate the quote.
2. **Paste the message below.** Attach demo-update.txt from this folder. Review the extracted text and click Build brief.

> We need a modern website for our bakery. Customers must browse the menu and order cakes. Maybe add online payments later. Our team will provide photos. Budget is ₹40,000. Launch by 10 June.

3. **Show evidence.** Click the menu quote and show the highlighted words. Show that the website is confirmed while “modern” needs a reference. Point out that the attachment and original request give different launch dates. The system flags both for review. The coverage percentage measures how much information is available, not whether the project is approved.
4. **Resolve uncertainty.** In Questions choose a deadline, click Review reply and enter “Launch by 20 June”. Check the box to replace the competing dates after reviewing them. Apply the reply. For the tentative payments question enter “No online payments”. Check Excluded, then apply. The original remains in the source panel.
5. **Show the result.** Open Brief. Check that payments appear under exclusions and stay out of the delivery checklist. Print to PDF or save Markdown. Open Saved briefs and reopen a prior version.
6. **Explain the engineering.** The local engine uses phrase boundaries, rules, design vocabulary and source positions. Optional language models propose categories and uncertainty. Flask rejects unmatched quotations. A matching quote checks provenance, not semantic correctness. A reviewer can still change a wrong classification.

## Honest submission notes

The team should record real contributions, feedback and test observations. Do not describe the rule engine as a trained model. Disclose the AI development assistance described in README. Report only providers tested on the demo machine. The browser and extraction tests are automated checks, not user feedback.

## Additional features to demonstrate

- Choose a requirement's priority separately from its confirmation status. Generate WhatsApp or email clarification text from Questions.
- Save a portfolio website brief with a budget of ₹30,000. Edit the client message to add a shopping cart and online payments. Rebuild and compare with the earlier version to highlight added scope.
- Expand Delivery progress in the Brief tab and complete a task. Reopen the latest saved version to demonstrate persistence.
- Choose the client export to omit the internal evidence appendix or the team export to retain it.
