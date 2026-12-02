---
title: ""
layout: landing
---

<div class="book-hero">

# Yujun Heo (허유준) {anchor=false}

{{% columns ratio="3:1" %}}
I am a second-year student in the integrated Ph.D. program at <a href="http://aisemi.hanyang.ac.kr/" class="external-link" target="_blank">HYU AISEMI</a>, advised by Prof. <a href="https://scholar.google.co.kr/citations?user=YPT98zwAAAAJ&hl=en" class="external-link" target="_blank">Jungwook Choi</a> at the <a href="https://sites.google.com/view/aihalab/" class="external-link" target="_blank">AIHA Lab</a>.<br>
Previously, I received my B.Eng. in Electronic Engineering from <a href="https://hanyang.ac.kr/web/eng" class="external-link" target="_blank">Hanyang University</a>. <br>
My research focuses on <span class="underline">Efficient On-Device Inference Engines for Embodied AI</span>, grounded in
<span>Efficient Algorithms and Systems for Multimodal Foundation Models</span>.
<---> 
<div>
  <div class="profile-img">{{< image src="https://avatars.githubusercontent.com/u/60772480?v=4" alt="Profile Image" title="Profile Image" loading="lazy" >}}</div>
  <a href="https://github.com/ordidxzero" target="_blank" class="profile-link github">
    <span>{{< image src="/assets/github-mark-white.png" alt="Github" title="Github Logo" loading="lazy" >}}</span>
    <span class="btn-text">Github</span>
  </a>
  <a href="/docs" class="terminal-font profile-link docs">> open /docs</a>
  <!-- <a href="/posts" class="terminal-font profile-link blog">> open /blog</a> -->
</div>
{{% /columns %}}

</div>

# Publications
---
<!-- publications:start -->
<div class="pub-list">
<div class="pub-item">
<div class="pub-badges"><span class="pub-badge pub-badge-competition">AICAS 2026</span><span class="pub-badge pub-badge-award"><svg class="pub-badge-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 9H4.5a2.5 2.5 0 0 1 0-5H6"/><path d="M18 9h1.5a2.5 2.5 0 0 0 0-5H18"/><path d="M4 22h16"/><path d="M10 14.66V17c0 .55-.47.98-.97 1.21C7.85 18.75 7 20.24 7 22"/><path d="M14 14.66V17c0 .55.47.98.97 1.21C16.15 18.75 17 20.24 17 22"/><path d="M18 2H6v7a6 6 0 0 0 12 0V2Z"/></svg>1st Place</span></div>
<div class="pub-title">End-to-End System Optimization for Low-Latency Single-Request Vision Language Model Inference</div>
<div class="pub-authors">Damhyun Lee, Jongwon Lee, <strong>Yujun Heo</strong>, Sihwa Lee, and Jungwook Choi</div>
<div class="pub-citation">AICAS 2026 Grand Challenge on VLM Efficient Inference and Optimization for AI Chips (Track 1)</div>
<input type="checkbox" id="home-abstract-0" class="pub-abstract-toggle hidden" />
<div class="pub-links">
<label for="home-abstract-0" class="pub-button"><svg class="pub-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg>Abstract</label>
<a class="pub-button" href="https://ieeexplore.ieee.org/document/11762156" target="_blank" rel="noopener"><svg class="pub-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M15 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7Z"/><path d="M14 2v4a2 2 0 0 0 2 2h4"/><path d="M10 9H8"/><path d="M16 13H8"/><path d="M16 17H8"/></svg>Paper</a>
</div>
<div class="pub-abstract">Vision language models (VLMs) are increasingly deployed in latency-critical applications with limited opportunities for request batching. We present an end-to-end framework for single–request VLM inference that addresses three latency sources identified through profiling: fragmented operator execution, recurrent runtime dispatch, and bandwidth-sensitive single-token projections. The framework combines phase-specific fused execution, a preallocated runtime with bucketized CUDA Graphs, and custom GEMV kernels. We evaluate it through controlled A100 ablation and organizer-evaluated A800 and PPU deployments in the IEEE AICAS 2026 Grand Challenge. The complete deployment further incorporates visual-token and decoder computation reduction. On the A100, the core system reduces TTFT by 60.6% and improves generation throughput by 13.2×. The A800 deployment achieves 30.64 ms TTFT and 323.19 tokens/s with 70.00% accuracy, while the complete PPU system achieves 16.44 ms and 5419.08 tokens/s with 71.33% accuracy.</div>
</div>
</div>
<!-- publications:end -->
