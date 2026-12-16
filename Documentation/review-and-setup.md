# CFE review and external workflow setup

[Documentation](README.md) · [How to Make a CFE](how-to-make-a-cfe.md) · [Best practices](best-practices.md)

For Zooniverse approval, complete the checklist and send it to the reviewers. If you also want volunteers to reach the CFE from a standard Zooniverse project page, follow the [Lab instructions](#set-up-the-external-workflow-in-the-lab). You can skip the Lab section if your CFE stands alone.

## Prepare for the checklist

Use the [CFE Core Requirements Checklist](https://docs.google.com/document/d/1Dl55Vi1wPE5bWn7UoWKK8zGDOTrBRBTpCE5WAr3ibZQ/edit?usp=sharing) for the full requirements and exact wording. The following summary will help you plan the work.

- **Project and code.** Provide the CFE link, team leads, institutions and a maintained public GitHub repository with the open source code.
- **Volunteer experience.** Ask several people to sign in with their own Zooniverse accounts, follow the instructions and submit answers. Verify that their answers were recorded correctly. Provide a clear way to send feedback, such as a Talk board, email address or form.
- **Landing page.** Account for both classifications and interaction data such as clicks. If you store participant data yourself, provide the required terms, privacy and security information and link it visibly from the landing page. If you use Zooniverse storage and follow its terms, display the checklist’s specified statement there. If your terms differ from Zooniverse’s, follow the checklist’s instructions for providing your own terms even if Zooniverse stores the classifications.
- **Project association.** Indicate whether you have an associated standard Zooniverse project and its status. The Lab steps below apply when linking from such a project.

## Submit the CFE for review

1. Stay in touch with the CFE Share Space manager (Tom Donlon during the grant period) as you build. When you’re ready for review, the manager shares the [CFE Core Requirements Checklist](https://docs.google.com/document/d/1Dl55Vi1wPE5bWn7UoWKK8zGDOTrBRBTpCE5WAr3ibZQ/edit?usp=sharing). Use the current copy for your submission.
2. Make a copy, complete the checklist and email it to both Zooniverse PI [Laura Trouille](mailto:trouille@zooniverse.org) and CFE Portfolio Lead [Tom Donlon](mailto:tom@zooniverse.org).
3. Laura reviews each item and sends your team any questions or blockers. Respond to the questions and resolve all flagged items with the reviewers.

Reviewers consider whether the research fits Zooniverse’s scope. All flagged items must be resolved before approval. Pay particular attention to institutional affiliation. Zooniverse generally expects researchers to have an institutional affiliation and a plan to put volunteer contributions to use. If your team is unaffiliated, discuss this with the manager early.

For broader platform guidance, see [Zooniverse project review and Lab policies](https://help.zooniverse.org/getting-started/lab-policies/).

## Set up the external workflow in the Lab

Have your hosted CFE address and checklist ready. This step adds a button to the project page. You don’t need it to test the starters locally.

1. Email [contact@zooniverse.org](mailto:contact@zooniverse.org) with your project link and ask a Zooniverse administrator to enable **External workflow** under **Experimental Features** for the project.
2. Open the project in the [Project Builder Lab](https://www.zooniverse.org/lab). Add a new placeholder workflow and give it a title volunteers will recognize.
3. Below **Subject Sets**, find **External Workflow**. Enter the URL of the hosted CFE. Write the departure screen description volunteers will see before leaving Zooniverse. Choose the required redirect text according to whether the CFE follows Zooniverse terms, fill in the links and check it against the [current checklist](https://docs.google.com/document/d/1Dl55Vi1wPE5bWn7UoWKK8zGDOTrBRBTpCE5WAr3ibZQ/edit?usp=sharing).
4. Add a placeholder task. Its name and contents can be anything. The CFE presents the actual task.
5. Enable at least one associated subject set with unretired subjects (items still available for classification), or one whose retirement tracks CFE submissions. Save the changes.
6. Enable the workflow and check the public route below.

**Why the subject set matters.** Zooniverse uses available work to determine whether the workflow is ready. Without it the project can pause if no other active workflow has unretired subjects. If the CFE draws from a separate source, the placeholder set can differ from the research set. Monitor both as work runs out.

**For the supplied templates**, the configured workflow’s queue supplies the images. Attach the intended research set to that workflow. For example, if the Cats set is still attached to the workflow your CFE requests, volunteers may see cats alongside your research images. Check the [template setup instructions](../template_projects/docs/SETUP.md) before enabling it.

## Check the volunteer route

- [ ] The project page shows the new yellow workflow button labeled **External Workflow**.
- [ ] Selecting it opens the departure page. The description is correct and includes the checklist content.
- [ ] The departure page button opens the intended hosted CFE.
- [ ] A volunteer can load the right material there. Use the [test procedure](how-to-make-a-cfe.md#5-verify-one-saved-answer) on a designated test workflow to verify saving.

If the button is missing, check feature access, workflow activation and subject availability. If volunteers reach the wrong site, check the external URL. If the site opens with the wrong images, check the workflow ID and linked sets in the CFE’s [connection setup](../template_projects/docs/SETUP.md).
