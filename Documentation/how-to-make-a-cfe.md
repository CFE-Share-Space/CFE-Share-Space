# How to Make a CFE

[Documentation](README.md) · [Ask the community](https://github.com/CFE-Share-Space/CFE-Share-Space/discussions)

Suppose you have pairs of sky images taken a year apart. You want volunteers to spot changes. A **custom front end (CFE)** could let them blink between the two images at different speeds while keeping the same patch of sky in view.

Your first goal is to take one example all the way from a volunteer’s screen to an answer your team can analyze. You can do the first two steps with no programming experience. If you already have a task design, [start with a template](#3-try-a-working-example).

## 1. Decide whether you need a custom site

Try building the task in [Zooniverse Project Builder](https://www.zooniverse.org/lab) using the [Builder walkthrough](https://help.zooniverse.org/getting-started/). If volunteers can do the work with the available tools, you can run your project there. If an essential interaction is missing, sketch what you need and [discuss it with other builders](https://github.com/CFE-Share-Space/CFE-Share-Space/discussions).

With a CFE, your team supplies and maintains the website. Decide who will develop it, host it, respond to volunteers and analyze the results. Read the [CFE Core Requirements Checklist](https://docs.google.com/document/d/1Dl55Vi1wPE5bWn7UoWKK8zGDOTrBRBTpCE5WAr3ibZQ/edit?usp=sharing) early so you can plan for [review](review-and-setup.md).

## 2. Write down one complete example

Write down what a volunteer should see, do and submit. Here’s how that might look for the sky survey.

| What to specify | Example for the sky survey |
| --- | --- |
| **Subject** — one item a volunteer sees | A pair of aligned images of the same sky region, with a stable pair ID |
| **Workflow** — the steps the volunteer follows | Switch between dates, inspect the center, answer one question and submit |
| **Task** — the question | “Does a new point of light appear inside the circle in the second image?” |
| **Classification** — one volunteer’s submitted response for a subject | For pair 42, the volunteer answered Yes |
| **Analysis** — how you will use multiple responses | Calculate the fraction of Yes answers for each pair and inspect cases where people disagree |

Give a colleague the instructions and three examples, one clear Yes, one clear No and one you find hard to judge. Watch them try the task without coaching. Decide how to handle an unreadable image before you collect data. See [tutorials and testing](best-practices.md#teach-the-task) for ways to try this with volunteers.

**If you need help building the site**, take your example to [Discussions](https://github.com/CFE-Share-Space/CFE-Share-Space/discussions). A useful first post might read “I need volunteers to switch between two aligned images without losing their zoom position. I tried showing both images side by side in Builder, but small changes were hard to see. Has anyone built a viewer that keeps the images aligned?” Only share examples you can post publicly.

## 3. Try a working example

The remaining steps involve running and editing code. If you’re working with a developer, give them your example from step 2. You can set up the test project in step 4 while they run the starter.

Download the [Share Space repository](https://github.com/CFE-Share-Space/CFE-Share-Space) using **Code → Download ZIP** and unzip it, or clone it with Git. Keep the full download for the test images. Copy one folder below, including hidden files, into a new project directory. Open a terminal there and follow **Run locally** in the linked README.

| Choose | Copy this folder | Settings in your copy |
| --- | --- | --- |
| [Python and Streamlit](../template_projects/templates/python/README.md) if you work in Python and can host a server | `template_projects/templates/python` | Copy `config.example.json` to `config.local.json` and edit the copy |
| [TypeScript and Vite](../template_projects/templates/typescript/README.md) for a browser app on a static site | `template_projects/templates/typescript` | Edit `config.example.json`. Anyone can read these settings, so keep secrets out of the file. |

Both starters show one sample image and ask “Does this subject match your criterion?” Choose Yes and click **Submit answer**. You should see a message that the answer stayed on your computer. Sign-in is disabled in this mode.

## 4. Connect a small test project

### In Project Builder

1. Sign in to [Project Builder](https://www.zooniverse.org/lab) and choose **Create a New Project**. Give it a recognizable name such as “Cats CFE test”. Use a separate project so practice answers stay out of your research data.
2. Under **Subject Sets**, create a group named “Cats”. In the downloaded repository, open [templates/demo_subject_sets/cats](../templates/demo_subject_sets/cats/README.md). Upload `manifest.csv` and the 15 JPEGs together. The CSV pairs each local label with its image. Choose `filename` as the image column. Check that the set contains 15 subjects.
3. Under **Workflows**, create a simple question with Yes and No answers. Attach the Cats set to this workflow, save and activate it. The starter displays its own question. This workflow determines which images Zooniverse can send it.
4. Record the numeric IDs for the project, workflow and subject set. Look in the address bar as you open each item in Builder. See [finding IDs](../template_projects/docs/SETUP.md) if you can’t find one. Labels such as `cat01` identify files in the manifest and won’t work as IDs.

The [recorded local tests](../template_projects/docs/TESTING_LESSONS.md) used a public development project. The cats folder doesn’t document photo permissions. Use images you have permission to share for a public test.

### In the starter

Edit the settings file from step 3. Keep the other fields in place. Enter the three IDs as quoted numbers in `projectId`, `workflowId` and `subjectSetId`. For a test project on www.zooniverse.org, leave `environment` as `"production"`. This selects the regular Zooniverse service, called Panoptes. Set `mode` to `"live"` and keep `allowLiveSubmission` set to `false`.

Follow **Test Zooniverse login locally** in your starter README. TypeScript ships with blank `oauthClientId` and `oauthRedirectUri` fields. Copy the public settings from its README. Python includes the local settings. Restart the app and reload the page.

You should see a cat and be able to select an answer while **Submit answer** stays disabled. An empty queue means there’s no image available to you. Check the workflow is active and the set is attached with work remaining. Changing `subjectSetId` alone only checks access to the set.

## 5. Verify one saved answer

Both starters use `http://localhost:3002/` for the sign-in callback, where Zooniverse returns the result. For Streamlit, stop any TypeScript server using port 3002 and keep the original Streamlit tab open at `http://localhost:8501/`.

1. Confirm you’re connected to the test project. Set `allowLiveSubmission` to `true` and restart the app. Submissions now create real records.
2. Sign in with Zooniverse using a project owner or editor account. Write down the number beside **Subject** before submitting Yes. The next image may load immediately.
3. Copy the classification ID from **Last server receipt**. The payload preview alone tells you only what the app tried to send. If the result is uncertain, check the project records before submitting again.
4. Follow your starter README to run `scripts/verify_classification.py` with the classification ID, `--answer yes` and `--verify-account`. Use the same account. The script retrieves the saved classification from Panoptes and checks the project, workflow, answer and account.
5. Compare `links.subjects` in the result with the subject number you wrote down. The script checks for a subject link but can’t tell which image you saw.

## 6. Adapt the task and prepare for review

For the sky survey, each subject needs two images. Both starters currently display only the first image they find. Start in [app.py](../template_projects/templates/python/app.py) or [main.ts](../template_projects/templates/typescript/src/main.ts). Load both dates in a known order, keep the same zoom and position when switching, and label the date on screen. Try a pair where you know which date contains the new source. Reversing the dates would change the answer.

The starter saves Yes as `[{"task":"cfe","value":{"schema_version":1,"answer":"yes"}}]`. Your analysis code should look for the task key `cfe` even if Builder calls its first question `T0`. Agree on the [saved answer format](../template_projects/docs/ARCHITECTURE.md) with whoever analyzes the data. If you add a third answer, update the controls, validation, verification script, tests and analysis together. Repeat the saved-answer check and [analyze a pilot batch](best-practices.md#release-a-pilot-batch).

Host the site at a stable address. Verify sign-in with a callback configured for that host, then repeat the test from another device. The local tests cover neither hosted sign-in nor deployment. A hosted Streamlit app cannot use the volunteer’s localhost as its receiver.

Follow [CFE review and external workflow setup](review-and-setup.md) to submit the checklist and connect the project page. Plan [volunteer support and results updates](best-practices.md#support-volunteers) before inviting people to participate.
