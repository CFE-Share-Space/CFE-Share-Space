# CFE best practices

[Documentation](README.md) · [How to Make a CFE](how-to-make-a-cfe.md) · [Review and setup](review-and-setup.md)

These are suggestions drawn from CFE projects and [Zooniverse’s best practices](https://help.zooniverse.org/best-practices/). For approval requirements, use the [CFE Core Requirements Checklist](https://docs.google.com/document/d/1Dl55Vi1wPE5bWn7UoWKK8zGDOTrBRBTpCE5WAr3ibZQ/edit?usp=sharing).

## Teach the task

Ask someone outside the research team to try one subject while you watch. Let them talk through what they see and decide when to submit. If you find yourself explaining a control, put that explanation where they needed it.

- **Tutorial** — Walk through one complete example, from inspecting the subject to submitting. Let people replay it without losing their place.
- **Task help** — Answer the question most likely to arise at that step. For a blinking sky image, show how to distinguish a new point of light from a shift affecting every star.
- **Field guide** — Keep labeled examples of common cases, look-alikes and ambiguous cases within reach. Explain what to do when the evidence is inconclusive.

Try keyboard navigation, zoom and a small screen. Pair color cues with text or shapes. Check that people can open help and return to an unfinished answer. See [Building a Great Project](https://help.zooniverse.org/best-practices/1-great-project/) and [examples from other projects](https://help.zooniverse.org/best-practices/resources/).

## Release a pilot batch

The [cats demo](how-to-make-a-cfe.md#4-connect-a-small-test-project) tells you whether answers reach Zooniverse. For a pilot, use a small sample of your own research material and the question you intend to ask volunteers.

When subjects are assigned randomly across a large collection, many may accumulate a few answers before any reach **retirement**, the point when the system stops offering them. A progress bar based on retired subjects can look stuck. A smaller batch gives volunteers a visible milestone and your team a chance to combine answers while you can still change the task.

1. Choose a small, varied sample with known examples and difficult cases. Keep a stable identifier for each item so you can match answers to source data.
2. Upload the sample in [Project Builder](https://help.zooniverse.org/getting-started/) or follow the [Panoptes Python client tutorial](https://panoptes-python-client.readthedocs.io/en/latest/user_guide.html). With the client, link each subject to the project, add its media with `add_location()`, save it and add the saved subjects to a subject set with `subject_set.add()`.
3. Make only the pilot available through the CFE’s subject source. For the starters, attach the pilot set to the active workflow in Builder. Check which subjects actually appear.
4. Retrieve a [classification export](https://help.zooniverse.org/next-steps/data-exports/). Match the saved answers to your examples and try your aggregation method, the rule for combining several responses into one result. For Yes/No tasks, compare the fraction of Yes votes on known positives and negatives. For example, if four of five people report a new star in a pair where nothing changed, check the image alignment and date labels before deciding how many Yes votes to require.
5. Check that retirement and displayed progress agree with the work remaining. If volunteers repeatedly misread the same case, revise the instructions and retest. Record which version of the question and answer format each batch used before releasing more subjects.

## Explain data use and machine learning

Before uploading, check media permissions and review [Lab policies](https://help.zooniverse.org/getting-started/lab-policies/). Inspect sample files and metadata for private details. Explain what the external site collects, where responses go, who can access them and how volunteers can raise privacy concerns. Include any separate analytics or storage your team operates.

If you use AI or machine learning at any stage, describe what it does and where people’s judgments matter. For example, “A program selects image pairs that may have changed. Your answers help us check those candidates. We also show a random sample to look for changes the program missed.” Use an example that reflects your actual process. Invite questions and have someone outside the field check the explanation. See [Zooniverse guidance on AI and ML](https://help.zooniverse.org/next-steps/ai-ethics/).

## Support volunteers

**Before launch**, put a feedback link where people can find it while classifying. If you have a Zooniverse project, link to its Talk board and pin instructions for reporting problems. Otherwise, try a form or an email address. Decide who will answer questions and fix technical issues during the [launch rush](https://help.zooniverse.org/best-practices/2-launch-rush/). If you have an external workflow, try the [departure page](review-and-setup.md#check-the-volunteer-route) and find your way back to Talk.

**If sign-in is blocked**, ask which browser and step failed and request the wording of any warning with personal information removed. Never ask for passwords, tokens or a full redirect URL. Some volunteers have reported Norton warnings during sign-in. Check the site address and sign-in configuration with the developer. Investigate warnings with the vendor or local IT before advising volunteers. Avoid asking people to disable protection or bypass a warning.

**While the project runs**, check for messages each week. Turn recurring questions into field guide entries. When you follow up on an unusual subject, tell the people who flagged it what you found. See [In for the Long Haul](https://help.zooniverse.org/best-practices/3-long-haul/).

**When work ends or pauses**, update the CFE and project announcement so volunteers know what happened. Thank them through your usual channel, link to the Results page and give a date for the next update if analysis continues. Check the external link before taking a server offline. Follow [Closing Out Thoughtfully](https://help.zooniverse.org/best-practices/4-sunset/) to preserve a useful project record.
