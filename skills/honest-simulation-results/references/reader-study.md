# A small reader study

To test a detection model with people. This is a starting point, not a substitute for a statistician or an ethics board. If the study is for a university, a hospital or a publication, ask first whether it needs approval.

## Design

- **Conditions:** choose a few that the model and the simplest alternative (SNR alone, for example) rank in opposite orders. If both predict the same ranking, the study cannot tell them apart.
- **Difficulty:** predicted detection between about 25 and 85%. Near 0 or 100%, everyone scores the same.
- **Images:** half with a lesion, in a mixed order, without feedback.
- **Answers:** the reader points to the place. With yes or no answers, a noise spot elsewhere counts as a find. Score the model the same way.
- **Confidence:** a rating scale allows an ROC analysis and keeps "I almost said yes". It costs time per image. Decide after the pilot.
- **Practice:** ring the lesion on the same image after each answer. "There was one" teaches nothing to someone who missed it.

## Things that give the answer away

- Image size or square pixels that reveal the matrix, and with it the condition. Interpolate, and show every image at one size.
- Brightness scaled per image. Fix the window.
- File names, order or captions that name the condition.
- Zoom or brightness controls that some readers use and others don't.

## People's data

- Collect as little as the analysis needs: role and years of experience, not names.
- Store under a random code, locally. Say what is stored and where before starting.
- Tell people they can stop at any time.

## Pilot

Read 40 to 50 images yourself, or have a colleague do it, before inviting anyone. Look for faults in the set-up, not for results. Keep pilot answers out of the analysis by their file name and by a check in the loader.

## Analysis

1. Write down the rule for success before collecting data, for example: within 10 points on people not used for fitting, and the same ranking of conditions.
2. Fit free values, such as reader efficiency, on some people, and test on the others.
3. Do the same for the simplest alternative. If it predicts as well, the model adds nothing.
4. Report each person's false alarm rate beside their detection rate.
5. Test the analysis on simulated readers with a known answer before using it on real ones.
6. Give the numbers of people and lesions per condition. With 5 lesions in a condition, a rate says almost nothing.
