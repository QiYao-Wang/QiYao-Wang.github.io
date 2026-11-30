# 大模型时代的强化学习入门

本页沿原教程八章的知识顺序作中文选译与重述，合并重复说明，补充必要的概念辨析。重要术语保留英文，公式统一记号；它不是原论文全文的逐句译本。完整推导、参考文献及未展开的材料，可在[英文阅读页](reader-en.html)和[原版 PDF](assets/rl-without-tears.pdf)中对照。

## 1. 为什么大语言模型需要强化学习？ {#introduction}

强化学习（Reinforcement Learning，RL）研究怎样从行为的后果中学习。智能体执行动作，环境返回反馈，训练再调整策略，让未来更容易产生高回报的行为。传统教材常从游戏或机器人出发，这份教程从大语言模型（Large Language Model，LLM）出发：输入是提示，行为是生成回答，反馈可以来自人的偏好、奖励模型、代码测试或工具执行结果。

预训练与监督微调主要回答“应该模仿什么文本”。但我们希望模型做到的很多事情，更容易评价而不容易穷举示范：一道题可以有多种正确解法，一个工具任务可以有多条成功路径，一段回答是否有帮助也常要看整体。RL 让模型先产生候选行为，再根据评价改变这些行为出现的概率。

基于人类反馈的强化学习（Reinforcement Learning from Human Feedback，RLHF）用人类偏好指导模型；推理与智能体训练则进一步使用验证器、工具、环境和积累的经验。共同结构都是“生成 → 评价 → 更新”，区别在于行为是什么、反馈从哪里来、怎样把反馈分配回决策。

对 NLP 读者，主要障碍往往是术语映射。RL 里的状态、动作、策略、轨迹、回报与优势，对应 LLM 训练中熟悉的上下文、token、概率分布、生成序列、评分和更新权重。先把两套语言接起来，PPO、GRPO 等算法才不会成为孤立公式。

**阅读路线：**第 2 章建立映射；第 3 章搭起 PPO 式 RLHF；第 4 章改进奖励、优势与效率，并介绍 DPO；第 5–7 章扩展到推理、交互智能体和多模态；第 8 章讨论尚未解决的问题。

## 2. 从 token 生成到序贯决策 {#preliminaries}

### 2.1 大模型的概率视角 {#llm-fundamentals}

给定提示 $x$，模型逐个生成 token，得到回答 $y=(y_1,\ldots,y_T)$。自回归（autoregressive）分解为：

$$\pi_\theta(y\mid x)=\prod_{t=1}^{T}\pi_\theta(y_t\mid x,y_{<t}),\qquad
\log\pi_\theta(y\mid x)=\sum_{t=1}^{T}\log\pi_\theta(y_t\mid x,y_{<t}).$$

这不是单纯的语言建模背景：它说明，提高一整条回答的概率，可以分解成对其中每一步 token 概率的调整。后面的策略梯度正依赖这一点。

**预训练（pre-training）**用大规模语料的下一 token 预测建立语言与知识能力，但预测文本不等于满足用户意图。**提示（prompting）**改变输入上下文，不更新参数；上下文学习（in-context learning，ICL）通过示例表达任务，zero-shot、one-shot、few-shot 分别对应没有、一个或多个示例。思维链（Chain of Thought，CoT）提示要求展示中间推理，但生成了推理文字，不代表每一步都正确。

**监督微调（Supervised Fine-Tuning，SFT）**则在输入—输出对上更新参数：

$$\mathcal L_{\mathrm{SFT}}(\theta)=-\mathbb E_{(x,y)\sim\mathcal D}\sum_t\log\pi_\theta(y_t\mid x,y_{<t}).$$

提示 token 通常作为条件，损失主要计算在目标回答部分。SFT 模型常作为 RL 的起点：它已经知道怎样遵循指令，后续反馈再帮助它区分多个形式上合理的回答。

推理（inference）阶段的解码方式也有区别。贪心解码（greedy decoding）每步取最大概率 token；束搜索（beam search）保留若干候选前缀；采样（sampling）从分布抽取 token，可配合温度、top-k 或 top-p。RL 需要探索，因此采样尤其重要。若实际 rollout 使用了温度或截断，训练中记录的行为概率也应与真正的采样分布相符。

### 2.2 RL 的对象如何对应 LLM？ {#rl-fundamentals}

| RL 概念 | LLM 中的对应物 | 需要注意什么 |
|---|---|---|
| 智能体 Agent | 作出生成或工具调用决策的模型 | 与外部环境区分 |
| 状态 State $s_t$ | 提示与已生成前缀 $(x,y_{<t})$ | 交互任务还可能包含工具观察和记忆 |
| 动作 Action $a_t$ | 下一个 token $y_t$ | 也可在更粗粒度上定义为整次工具调用 |
| 策略 Policy $\pi_\theta$ | 下一步动作的条件分布 | 策略是分布，不只是一条生成文本 |
| 奖励 Reward $r_t$ | 当前一步或最终输出得到的评价 | 不等于从现在起的累计回报 |
| 环境 Environment | 反馈、状态转移、工具与执行系统 | 不是只有一段提示文字 |
| 轨迹 Trajectory $\tau$ | 状态、动作和反馈的序列 | 工具返回内容不是模型自主生成的动作 |

马尔可夫决策过程（Markov Decision Process，MDP）用状态、动作、转移和奖励描述交互。在普通文本补全中，把前缀和新 token 拼起来就得到下一状态；在工具任务中，环境执行动作后还会返回新的观察。如果观察不能完整揭示环境，实际问题可能是部分可观测的，不能因为输入被叫作“状态”就自动满足马尔可夫假设。

折扣回报（discounted return）与目标可写为：

$$G_t=\sum_{k=t}^{T}\gamma^{k-t}r_k,\qquad J(\theta)=\mathbb E_{\tau\sim\pi_\theta}[G_1].$$

$\gamma$ 是折扣因子。有限长度回答常取 $\gamma=1$；若只在回答结束时给分，前面各步的未来回报都含有这份终局评分。

状态价值函数（state-value function）$V^\pi(s)$ 是从状态 $s$ 出发、按策略继续行动的期望回报；动作价值函数（action-value function）$Q^\pi(s,a)$ 是先选定动作 $a$、之后再按策略继续的期望回报。由此定义优势（advantage）：

$$A^\pi(s,a)=Q^\pi(s,a)-V^\pi(s).$$

优势表达“这个选择比当前状态下通常的选择好多少”。它是相对比较，不是绝对质量评分。

## 3. 一步步搭起 PPO 式 RLHF {#rl-training}

### 3.1 奖励不可微，怎样训练策略？ {#policy-gradient}

测试通过与否、人工偏好和离散 token 采样都不一定能直接反向传播。策略梯度（policy gradient）不要求对奖励函数求导，而是改变获得不同奖励的行为的概率。固定提示时，若奖励 $R(x,y)$ 不显式依赖参数，利用对数导数恒等式：

$$\begin{aligned}
\nabla_\theta J(\theta)
&=\sum_y R(x,y)\nabla_\theta\pi_\theta(y\mid x)\\
&=\mathbb E_{y\sim\pi_\theta}\left[R(x,y)\nabla_\theta\log\pi_\theta(y\mid x)\right].
\end{aligned}$$

对若干条采样回答求平均，就得到 REINFORCE 类型的估计器。高奖励回答推动对应 token 更常出现，低奖励回答的相对权重较小。若奖励包含依赖当前参数的 KL 项，其梯度处理需要与目标一致，不能机械套用“奖励恒定”的推导。

### 3.2 序列奖励怎样传到 token？ {#temporal-decomposition}

把对数概率展开，序列级梯度就成为 token 级梯度之和：

$$\nabla_\theta J=\mathbb E\left[R(x,y)\sum_t\nabla_\theta\log\pi_\theta(y_t\mid x,y_{<t})\right].$$

在一般序贯任务中，可以用从当前动作起的未来回报 $G_t$，避免把动作发生前已经获得的奖励也算作该动作的贡献。这利用了因果顺序，但不意味着已经定位了推理错误：一条失败回答可能只在早期某一步出错，给所有 token 同一个负面信号仍很粗糙。长程推理和 Agent 任务会进一步放大信用分配问题。

### 3.3 基线、价值模型与优势 {#variance-reduction}

直接使用原始奖励通常噪声很大。减去与当前动作无关的基线 $b(s)$，在适当条件下不改变期望策略梯度，因为

$$\mathbb E_{a\sim\pi_\theta(\cdot\mid s)}\left[b(s)\nabla_\theta\log\pi_\theta(a\mid s)\right]
=b(s)\nabla_\theta\sum_a\pi_\theta(a\mid s)=0.$$

训练中常用价值模型估计 $V(s_t)$，构造 $\widehat A_t=G_t-V(s_t)$。把优势作为策略更新权重时通常停止其梯度；价值模型通过自己的回归损失更新。基线的意义是让模型学习“比预期更好”的动作，合适的基线可以降低方差，但任意一个估计器并不保证一定降方差。

| 模型 | 职责 | 典型更新方式 |
|---|---|---|
| 策略模型 Policy / Actor | 生成回答，学习更好的决策 | 由策略损失更新 |
| 奖励模型 Reward Model，RM | 评价一条输出的质量 | 单独训练，策略优化时通常冻结 |
| 价值模型 Value Model / Critic | 预测当前状态的未来回报 | 随策略训练更新 |
| 参考模型 Reference Model | 提供限制策略偏移的参照 | 通常冻结 |

奖励模型和价值模型可以长得很像，都输出标量，但预测对象不同：前者评价行为，后者预测从某个状态继续的结果。

### 3.4 旧数据与重要性采样 {#importance-sampling}

生成 rollout 很贵，因此同一批样本常会用于多次参数更新。样本来自旧策略 $\pi_{\mathrm{old}}$，优化的却是当前策略 $\pi_\theta$。重要性采样（importance sampling）通过概率比处理分布不匹配：

$$\rho_t(\theta)=\frac{\pi_\theta(a_t\mid s_t)}{\pi_{\mathrm{old}}(a_t\mid s_t)}.$$

比值大于 1，表示当前策略比采样策略更偏好这个动作。严格的序列分布变换涉及整条轨迹的概率比及支持集条件；PPO 使用的是旧策略状态上的局部 surrogate objective（替代目标），不能把一个 token 的比值当作已经精确校正所有历史状态分布。

**记号辨析：**本中文版用 $\pi_{\mathrm{old}}$ 指产生当前批数据的行为策略，用 $\pi_{\mathrm{ref}}$ 指 KL 正则化的参考策略。它们有时从同一个模型初始化，但之后的刷新频率和用途不同。

### 3.5 PPO：限制更新的激励，而不是硬锁住参数 {#ppo}

近端策略优化（Proximal Policy Optimization，PPO）使用剪裁目标：

$$L_{\mathrm{clip}}(\theta)=\mathbb E_t\left[\min\left(\rho_t\widehat A_t,\operatorname{clip}(\rho_t,1-\epsilon,1+\epsilon)\widehat A_t\right)\right].$$

这里最大化 $L_{\mathrm{clip}}$；写成训练损失时取负号。正优势动作的概率提高到上边界以后，该样本不再因为继续提高比值而获得更多收益；负优势动作的概率降低到下边界以后，也不再奖励进一步降低。剪裁作用在目标上，并非把参数或最终概率比强制投影回区间，其他样本的更新仍可能使它越界。

![PPO 对正、负优势的剪裁示意，来自原教程](assets/figures/fig-ppo-clip.png)

RLHF 还常通过 KL 散度限制策略偏离参考模型：

$$J_{\mathrm{reg}}=\mathbb E_{y\sim\pi_\theta}[R(x,y)]-\beta D_{\mathrm{KL}}\bigl(\pi_\theta(\cdot\mid x)\Vert\pi_{\mathrm{ref}}(\cdot\mid x)\bigr).$$

剪裁主要面向一次更新相对采样策略的变化；KL 正则主要面向参考策略的长期偏移，两者不应混为一谈。一个采样 token 的对数比 $\log\pi_\theta-\log\pi_{\mathrm{ref}}$ 可以为负；在正确采样分布下取期望才对应非负的 KL，不能要求每个样本的“KL 估计”都非负。

### 3.6 奖励模型怎样从偏好中学习？ {#reward-models}

人类反馈可以是绝对评分、多个候选的排序，或者两个回答之间的选择。成对偏好（pairwise preference）通常更容易标注。给定同一提示的优选回答 $y_w$ 与较差回答 $y_l$，常用 Bradley–Terry 模型将分数差转为偏好概率：

$$P(y_w\succ y_l\mid x)=\sigma(r_\phi(x,y_w)-r_\phi(x,y_l)),\qquad
\mathcal L_{\mathrm{RM}}=-\mathbb E\log\sigma(r_\phi(x,y_w)-r_\phi(x,y_l)).$$

$\sigma$ 为 sigmoid。训练鼓励优选回答分数更高，但该目标主要识别相对分数，不自动赋予绝对分值统一语义。训练好的 RM 能给大量新回答评分，因而把昂贵的人类标注扩展成可反复调用的反馈服务。

### 3.7 完整工作流 {#complete-workflow}

1. 用高质量示范准备 SFT 初始策略，用偏好对训练 RM。
2. 从提示集合抽取任务，由当前采样策略生成 rollout，保存 token、mask 和行为 log probability。
3. RM 或验证器给出奖励，参考模型提供正则信息，Critic 估计状态价值。
4. 计算优势，做若干次策略与价值更新，监控 KL、剪裁比例、奖励和真实任务表现。
5. 刷新采样策略，采集新轨迹，再进入下一轮。

![PPO 式 RLHF 工作流，来自原教程](assets/figures/fig-ppo-workflow.gif)

RLHF 是整个反馈系统，不只是一条 loss。奖励评分上涨、生成变长、验证集表现改善，可能不是同一件事，必须分别记录。

## 4. 改进奖励、优势和训练效率 {#improved-rl}

### 4.1 更好的奖励并不只是更大的 RM {#advanced-reward-models}

**自动偏好数据（automatic preference data）**用强模型或验证器比较候选，降低人工成本。但模型评审会继承位置偏差、文风偏好和知识错误；换序比较、多样化候选、清楚的评审提示以及混合人工反馈，都用于控制这些问题。

**奖励塑形（reward shaping）**增加中间信号，缓解只有终局分数的稀疏性。标准的基于势函数的形式为：

$$r'_t=r_t+\gamma\Phi(s_{t+1})-\Phi(s_t).$$

中文版采用状态势函数的标准记号。在满足终止与边界条件时，新增项沿轨迹相消，可保留原问题的策略排序；任意加入“格式好”“步骤长”等分数却没有这样的保证。中间奖励可能帮助学习，也可能诱导模型优化替代目标。

**奖励泛化（reward generalization）**关心 RM 能否评价策略不断变化后产生的新回答。策略主动寻找高分，可能暴露静态验证集上看不到的弱点，形成奖励投机（reward hacking）或过度优化（overoptimization）：奖励升高而真实质量下降。奖励模型集成、正则化和更丰富的偏好数据有助于缓解，但不能保证消除。

**生成式奖励模型（generative reward model）**把评价变成语言生成任务，例如生成选择标签或判断说明。**基于评分准则的奖励（rubric-based reward）**则显式列出正确性、完整性、证据、指令遵循等维度；rubric 可以是整体评价、逐项评分、检查清单或分层结构，也可以针对输入生成。评价标准更透明，不等于判断本身一定正确。

RM 的评价应同时看三种问题：成对排序能否选对优选回答；多候选排序能否选出最好的；真正用它训练策略以后，下游表现是否改善。前两者便宜，第三种昂贵却最接近最终用途。不能把静态偏好准确率当成下游 RL 收益的充分条件。

### 4.2 从 Monte Carlo、TD 到 GAE {#better-advantage}

蒙特卡洛（Monte Carlo，MC）等待完整轨迹，用观测回报估计结果，通常噪声较大。时序差分（Temporal Difference，TD）用“即时奖励 + 下一状态价值”进行自举（bootstrapping）：

$$\delta_t=r_t+\gamma V(s_{t+1})-V(s_t).$$

这样不必完全依赖遥远的终局观测，却会受到价值估计误差影响。广义优势估计（Generalized Advantage Estimation，GAE）把多个时间尺度的 TD 残差混合：

$$\widehat A_t^{\mathrm{GAE}}=\sum_{l=0}^{T-t}(\gamma\lambda)^l\delta_{t+l}
=\delta_t+\gamma\lambda\widehat A_{t+1}^{\mathrm{GAE}}.$$

较小 $\lambda$ 更依赖短期自举，较大 $\lambda$ 更接近完整回报。终止状态通常设置零价值；长度截断是否应当自举，要根据任务语义处理，不能把所有截断都当成自然结束。

### 4.3 GRPO：让同题回答互相比较 {#grpo-section}

组相对策略优化（Group Relative Policy Optimization，GRPO）对同一提示采样 $G$ 个回答，用组内奖励构造优势，从而省去单独的 Critic。常见的结果奖励版本为：

$$\bar R=\frac1G\sum_iR_i,\qquad
\widehat A_i=\frac{R_i-\bar R}{\operatorname{std}(R_1,\ldots,R_G)+\varepsilon}.$$

再把这份相对优势用于回答中各生成 token 的 PPO 式剪裁更新，并按具体实现加入正则和归一化。这里 $\varepsilon$ 是数值稳定项，与 PPO 剪裁范围的 $\epsilon$ 含义不同。

![GRPO 从同题多条轨迹获得相对优势，来自原教程](assets/figures/fig-grpo.gif)

若组内奖励为 $[1,0,0,0]$，成功回答具有正优势，其余为负；若全部为 0 或全部为 1，中心化后的结果奖励信号为零。这不代表 KL 等其他项也无梯度。GRPO 省掉价值模型，但仍要支付多条 rollout 的成本；优势的组内标准化还会改变不同提示的相对权重，不能简单叫作无代价的 PPO 替代。

### 4.4 预算应该花在哪里？ {#efficient-rl}

原教程把开销拆成生成、评分和辅助模型。KV cache、批处理、量化与推测解码（speculative decoding）改善推理效率；动态采样（dynamic sampling）则改变哪些题值得探索。一个示意策略是先生成贪心回答并评分，减少在已经很容易或当前几乎不可能成功的题上的重复采样，把预算留给有可区分奖励的题。

阈值需要定期更新：题目会随模型能力改变，过早永久丢弃困难题会限制能力边界。一次失败也不足以证明成功概率为零。抽样策略改变训练分布，因此既要比较单位 token 的收益，也要检查覆盖与泛化。

轻量奖励（lightweight rewards）可以来自答案匹配、单元测试、JSON 格式验证或小型 RM。规则便宜、口径明确，但“合法 JSON”不意味着内容有用，“通过有限测试”不意味着程序普遍正确。蒸馏、剪枝、量化和 MoE 可以压缩评分开销，也可能损失细微判断能力。系统总成本必须包括 rollout 与验证，而不是只统计反向传播时间。

### 4.5 DPO：直接从偏好优化策略 {#dpo-section}

直接偏好优化（Direct Preference Optimization，DPO）在基本形式中不显式训练 RM，也不需要在线 rollout—评分—更新循环，而是直接使用偏好对。对带 KL 正则的最优策略，奖励可以表示为相对参考策略的对数概率加一个只依赖提示的项；在同题两个回答的分数差里，后者抵消，从而得到：

$$\mathcal L_{\mathrm{DPO}}=-\mathbb E\log\sigma\left[\beta\left(
\log\frac{\pi_\theta(y_w\mid x)}{\pi_{\mathrm{ref}}(y_w\mid x)}-
\log\frac{\pi_\theta(y_l\mid x)}{\pi_{\mathrm{ref}}(y_l\mid x)}\right)\right].$$

目标要求优选回答相对参考模型的提升，大于较差回答相对参考模型的提升。不是只提高 winner 概率，也不是把 RM 的评分直接作为标签。DPO 的实现接近监督学习，工程链路较短，但静态偏好数据的覆盖仍是限制；当任务需要在新状态下不断探索，在线 RL 的优势不会因为公式变简洁而消失。

## 5. 面向推理的 RL：找到答案，还是学会找到答案？ {#reasoning}

### 5.1 推理时计算与验证 {#test-time-scaling}

推理时扩展（test-time scaling）把更多计算花在同一个输入上。Best-of-N 生成多个完整答案再评分选择；多数投票依赖候选的答案分布；逐步验证评价中间过程；蒙特卡洛树搜索（Monte Carlo Tree Search，MCTS）把前缀视作节点、候选步骤视作边，通过选择、扩展、模拟和回传探索路径。

更多候选提高了找到好答案的机会，却不能保证选择器一定选对。结果奖励模型（Outcome Reward Model，ORM）评价最终答案；过程奖励模型（Process Reward Model，PRM）评价中间步骤。PRM 可以定位局部问题，但标注、校准和抵抗投机都更困难。模型长篇自检也不能代替外部核验。

推理时搜索改善的是当前一次求解的行为；RL 则尝试把更好的行为变成参数中可复用的能力。二者可以互相供给数据，但不是同一种计算投入。

### 5.2 迭代训练与大规模探索 {#iterative-rl}

原教程以 DeepSeek-R1 的流程说明多阶段训练：高质量推理示范冷启动，推理导向的大规模 RL，拒绝采样（rejection sampling）与多任务 SFT，再进行更广泛目标的 RL。先获得探索能力，后续才有有价值的候选可筛选；筛选与 SFT 可以改善可读性和任务覆盖，最终阶段再平衡推理与一般指令遵循。

扩大题目和 rollout 数量，可以增加发现正确轨迹的机会，同时也会放大奖励漏洞与系统开销。可验证奖励强化学习（Reinforcement Learning with Verifiable Rewards，RLVR）在数学和代码任务中很有吸引力，因为部分结果可自动核验；但验证器仍可能有盲区，格式正确和任务正确也应分开计分。

训练进展不能只看平均奖励。需要同时检查一次采样成功率、多次采样覆盖、长度、真实计算开销与分布外表现。参考约束过强可能压制改进，过弱可能导致漂移；刷新参考模型是设计选择，不能与每批刷新旧策略混为一谈。

### 5.3 On-Policy Distillation：在学生真正走到的位置指导它 {#opd-section}

同策略蒸馏（On-Policy Distillation，OPD）让学生先生成轨迹，再让教师在学生实际访问的前缀上提供下一 token 分布。离线蒸馏通常使用教师生成的路径；如果教师走的路学生根本走不到，训练与部署就会存在状态分布差距。OPD 把反馈放回学生的真实错误附近。

![OPD 在学生生成的前缀上查询教师，来自原教程](assets/figures/fig-opd.gif)

教师分布能提供比终局正误更密集的监督，代价是额外教师前向计算。可用 KL 描述分布匹配，但 forward KL、reverse KL 和采样近似的含义不同；目标还要区分固定采样前缀上的梯度与对采样分布本身求导。OPD 的“on-policy”说明训练状态来自学生，不保证教师指导绝对正确。

## 6. Agentic RL：从生成回答到改变环境 {#agents}

### 6.1 规划与工具使用 {#agent-capabilities}

智能体强化学习（Agentic RL）的轨迹包括计划、工具调用、环境观察、记忆操作与最终结果。规划（planning）把目标分解为可执行步骤；工具使用（tool use）还要求决定是否调用、调用哪个工具、怎样构造参数、如何解释结果、何时停止。

原教程举例：根据时薪和工作时长计算报酬，再通过数据库 API 保存。正确计划不仅要算出 $12\times50/60=10$，还要正确读取单位、组织参数并验证写入。会说“我已经保存”与环境里真正出现记录，是两个不同的评价对象。

提示示例能建立交互模式，SFT 能教会模仿工具轨迹，RL 则利用执行结果优化选择，例如是否有必要多查一次、调用成本是否值得、失败后该如何恢复。环境返回的观察需要保留在上下文里，但策略损失通常只作用于模型生成的动作 token，不能训练模型去“控制”外部工具的文字输出。

### 6.2 环境本身决定可以学到什么 {#environment-design}

环境规定动作空间、转移、观察和成功标准。一个可训练的工具任务需要明确 schema、可执行 API、状态变化、错误消息与验证器。模拟环境若接受现实 API 不接受的参数，或只检查最终文本而不检查实际状态，代理就可能学会环境中的捷径。

手工构造环境昂贵，因此出现程序化与合成环境：先定义规格，构建执行组件，生成场景，让智能体交互，再验证结果并回收轨迹。扩大环境数量有用，但环境多样性与真实任务迁移需要另外验证，不能只统计生成了多少任务。

### 6.3 信用分配：哪里才是失败的原因？ {#credit-assignment}

信用分配（credit assignment）把最终反馈连接回此前的决策。任务失败可能来自最初的错误规划、某次工具参数错误、对观察的误读或最终回答错误。轨迹级成败很粗；计划级反馈检查子目标分解，步骤级反馈检查执行与解释，结果级反馈检查最终完成情况。

![长程交互中的信用分配，来自原教程](assets/figures/fig-credit-assignment.png)

过程监督、子目标验证和中间奖励可以提高信号分辨率，但局部正确的步骤未必推进全局目标。一个不断进行正确却无用的搜索的 Agent，也可能得到很多步骤分却永远不完成任务。需要让中间指标与最终目标保持一致。

### 6.4 经验怎样变成记忆、技能与改进？ {#agent-experience}

**记忆管理（memory management）**保存事实与经历，涉及检索、提取和更新。新增、修改、删除、不操作可表示为 `ADD / UPDATE / DELETE / NOOP`。把记忆管理器视作策略后，可以用未来任务表现作为奖励，而不必人工标注每次操作。但某条信息很久以后才有用，短期评分可能低估它；过时、矛盾与冗余记忆也会伤害决策。

**技能优化（skill optimization）**从多条经验中归纳可复用的工作流。记忆常保存“过去发生了什么”，技能则说明“遇到什么条件该怎样做、用哪些工具、怎样验证”。技能需要检索、适配和持续评价，不是把一段成功轨迹原样存起来就能泛化。

**轨迹改进（trajectory refinement）**利用错误反馈、反思和评审修正后续尝试。反思可以留在上下文中，也可以被筛选成训练数据；仅仅把反馈写进提示、没有参数更新，不应与基于策略梯度的 RL 混称。失败轨迹也有信息，但如果只训练最终成功样本，就可能丢掉“为什么此前失败”的诊断价值。

## 7. 多模态 RL：反馈接口相似，动作空间不同 {#multimodal}

### 7.1 多模态理解 {#multimodal-understanding}

视觉语言模型（Vision-Language Model，VLM）在图像、视频或音频条件下产生回答。只要输出仍是 token，就可以继续使用语言策略的概率表示，但输入状态多了感知信息。奖励不仅要看回答流畅，还要检查视觉依据、空间关系、时间关系与事实一致性。

多模态偏好数据和带事实校验的 RLHF 可用于减少幻觉，推理任务也可使用规则与验证器。难点在于评审者自身可能看错图像；如果奖励只偏好文字风格，策略可能学会写得更像“有依据”，却没有真正使用视觉内容。

### 7.2 扩散模型与流匹配 {#multimodal-generation}

扩散模型（diffusion model）的生成过程可以视作逐步去噪。给定文本条件 $c$，反向转移 $p_\theta(x_{t-1}\mid x_t,c)$ 是每一步的随机决策，完整去噪链是一条轨迹，最后图像的评价成为终局奖励。这使策略梯度能够调整生成路径，而不仅调整文字 token。

$$p_\theta(x_{0:T}\mid c)=p(x_T)\prod_{t=1}^{T}p_\theta(x_{t-1}\mid x_t,c).$$

把模型当作策略以后，参考约束、采样复用和组相对奖励等问题再次出现。奖励可能衡量文本一致性、美感或偏好，但高美感评分不保证遵守所有指令，生成模型也可能利用评分器的视觉漏洞。

流匹配（flow matching）学习连续时间速度场。若初始噪声固定，常见 ODE 采样路径是确定性的；不能直接给确定性转移套一个不存在的普通概率密度比。原教程介绍 Flow-GRPO：通过相应的随机化构造，把生成过程转成可采样、可计算转移概率的形式，再使用组相对反馈和 PPO 式更新。

$$p_\theta(a_t\mid s_t)=\mathcal N\bigl(a_t;\mu_\theta(x_t,t,c),\sigma_t^2I\bigr).$$

这里均值与速度场相关，噪声尺度控制随机性。对同一条件产生多条生成轨迹，以最终样本奖励形成组内优势。保持边际分布的随机转换有特定推导条件，不是任意向 ODE 加噪声都等价；具体公式应对照原文与对应方法。

## 8. 未来方向与学习检查 {#conclusion}

这份教程贯穿的主线是：先把模型行为表示为策略，再构建反馈，最后稳定地把反馈变成更新。文本、推理、工具与图像生成的外观不同，但奖励可信度、采样成本、信用分配和过度优化反复出现。

原教程列出四个方向：将 RL 从后训练扩展到预训练；降低在线采样与评分成本；预测不同基础模型、数据和奖励条件下的规模收益上限；以及持续从交互经验中学习的自演化系统。这些仍是研究问题，不是已经成立的通用训练配方。

**学完后应能回答：**为什么奖励模型与 Critic 不同？为什么旧策略不一定等于参考模型？为什么 PPO clip 不是硬约束？为什么 GRPO 全组同分会缺乏结果奖励信号？为什么 DPO 更简单却没有消除数据覆盖问题？为什么 Agent 成功必须检查环境状态？能把这些问题说清楚，比记住算法缩写更重要。

## 附录：怎样使用原项目的数据与系统清单 {#appendix}

原版附录列出 TRL、OpenRLHF、verl、ROLL、slime、SkyRL、AReaL 等训练系统，以及偏好、推理、多模态和智能体数据。系统名、数据集 ID、论文题名和 API 名保持英文，便于检索；此中文版不擅自翻译代码标识。

选系统先看是否支持所需算法、交互执行器、模态与异步 rollout；选数据先看反馈来源、许可、去重、验证方式和测试集污染，而不是只比较条数。原表注明编制时间为 2026 年 8 月，不应把它当作所有软件当前版本的功能承诺。详见[原版资源表](reader-en.html#systems)与[附录 PDF](chapter/appendix-datasets-and-systems.pdf)。

## 来源与中文版说明 {#references}

原作：Chenglong Wang、Hang Zhou、Tongran Liu、Jingbo Zhu、Tong Xiao，*RL without Tears: An Introduction in the Era of LLMs*（2026）。[原项目](https://github.com/NiuTrans/RL-without-Tears) · [原网站](https://niutrans.github.io/RL-without-Tears/) · [完整参考文献](reader-en.html#references)。

原项目声明采用 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。本站为 Qiyao Wang 整理的非官方中文选译与改编，使用 AI 辅助；合并了重复例子与说明，补充了公式适用条件，并统一旧策略、参考策略等记号。插图来自原项目，图内英文保留。中文新增说明也按 CC BY 4.0 提供。作者署名与原始引文保留，不表示原作者审阅或认可本译本。
