---
title: "rMuscle: Robotic Muscle Memory for Efficient Vision-Language-Action Model Inference"
date: 2026-12-07
description: "공장처럼 같은 작업이 반복되는 환경에서는 실행 간에 모델 내부 state까지 유사하다. 이를 이용해 VLM prefill에는 Context Cache, action denoising에는 Action Cache를 적용한다."
venue: "arXiv 2609.19104"
published_date: 2026-10-21
categories: ["VLA"]
tags: ["Caching", "π0.5", "systems"]
---

- 기존 VLA Inference 최적화 방법론들은 Embodied Workload의 특성을 고려하지 않았다.
- Factory에서는 반복적인 작업을 하기 때문에 반복적인 robot execution 간의 유사성이 존재한다. Observation, Action Trajectory, 심지어 모델 내부 state까지 유사함을 밝혀냈고, 이 특성을 이용해 Context Cache와 Action Cache라는 개념을 제안한다. FFN을 전부 계산하는 것이 아닌, 일부 입력에 대해서만 FFN을 통과시키고, 나머지는 기존 Output을 재사용한다. -> Approximation 방법론
- 이 방법은 반복적인 작업을 하는 factory 환경을 가정한다.