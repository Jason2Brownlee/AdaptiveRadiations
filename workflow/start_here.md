# Start reading Adaptive Radiations

[Book home](../content/_index.md) · [Introduction](../content/docs/00-introduction.md) · [Current task](next.md)

The first project ZIP contains the book, Hugo layouts and working records. Follow [Hugo and Git setup](setup.md) once on your Mac. The extracted directory already contains the site.

## Continue the book

1. Read the [project page](project.md) and the [current task](next.md). The [brief](research/brief.json) preserves the motivation and the assumptions that can change.
2. From the local directory containing the Makefile, use the commands below. Read the attachment list and paste the copied prompt into a fresh chat with the newly generated snapshot.
3. For later handoffs, follow the [update procedure](README.md#ordinary-use). Keep local layouts in place. For a separate question, use the [ad hoc prompt](ad_hoc.md).

```sh
make zip
make next
make prompt | pbcopy
```

The [one-time project instructions](project_instructions.txt) point to the live book files. The [history](history.md) preserves completed prompts. Use the current task for each new chat.
