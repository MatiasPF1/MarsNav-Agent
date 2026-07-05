# MarsNav-Agent

Rover mission decision simulator for Mars terrain navigation.

The idea: take a Mars rover image, segment the terrain, convert it into a risk map, compare possible routes, and have an agent decide whether to move, replan, stop, or request human review.

## Dataset

The dataset is not committed because it is large. The local `data/` folder is ignored by Git.

Expected local layout:

```text
marsnav-agent/
  data/
    label_keys.json
    ncam/
      images/
        edr/
        mxy/
        rng-30m/
      labels/
```

Use the MSL NavCam subset from the AI4Mars merged dataset to recreate this folder.
