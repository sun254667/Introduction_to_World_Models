# 正文目录

正文按四个单元组织，由根目录 `main.tex` 按顺序引入。修改某一章时，直接编辑对应 `.tex` 文件即可。

## 前言与符号

| 文件 | 内容 |
| :--- | :--- |
| `00-frontmatter/preface.tex` | 写在前面 |
| `00-frontmatter/acknowledgements.tex` | 致谢 |
| `00-frontmatter/symbols.tex` | 全书统一符号表 |

## 第一单元 基础

| 文件 | 章 |
| :--- | :--- |
| `01-foundations/ch01-intro.tex` | 第1章 世界模型简介 |
| `01-foundations/ch02-math.tex` | 第2章 世界模型的数学基础 |
| `01-foundations/ch03-multimodal.tex` | 第3章 多模态输入与全模态世界模型 |

## 第二单元 模型

| 文件 | 章 |
| :--- | :--- |
| `02-models/ch04-latent.tex` | 第4章 经典潜在状态世界模型 |
| `02-models/ch05-video.tex` | 第5章 视频生成世界模型 |
| `02-models/ch06-jepa.tex` | 第6章 JEPA 与表征空间预测 |
| `02-models/ch07-ssm.tex` | 第7章 状态空间模型与高效序列建模 |
| `02-models/ch08-geometry.tex` | 第8章 3D/4D 与几何世界模型 |
| `02-models/ch09-code.tex` | 第9章 代码世界模型 |

## 第三单元 系统

| 文件 | 章 |
| :--- | :--- |
| `03-systems/ch10-embodied.tex` | 第10章 具身基础模型 |
| `03-systems/ch11-driving.tex` | 第11章 自动驾驶世界模型 |
| `03-systems/ch12-multiagent.tex` | 第12章 多智能体世界模型 |

## 第四单元 评测与部署

| 文件 | 章 |
| :--- | :--- |
| `04-evaluation/ch13-eval.tex` | 第13章 评测、部署与展望 |

每章文件以 `\chapter{...}` 开始，以 `\end{refsection}` 结束。不要在章节文件中写 `\documentclass` 或 `\begin{document}`。
