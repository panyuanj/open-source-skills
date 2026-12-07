# Practical Agent Skills

八个可独立安装的 Agent Skills，覆盖官网调研、业务诊断、建设方案、内部报价分析、前端设计、技能开发和 AI 视频服务器运维。

## 技能清单

| 技能 | 用途 | 主要输出或行为 |
| --- | --- | --- |
| [company-website-research-report-v2](skills/company-website-research-report-v2/SKILL.md) | 根据公开官网证据开展企业调研 | 官网调研报告、URL 清单 |
| [business-understanding-report-v2](skills/business-understanding-report-v2/SKILL.md) | 从访谈、会议纪要和业务材料分析经营现状 | `03-业务理解报告.md` |
| [construction-solution-report-v2](skills/construction-solution-report-v2/SKILL.md) | 将已确认的业务问题转为建设范围、实施与验收方案 | `04-建设方案.md` |
| [quotation-analysis-report-v2](skills/quotation-analysis-report-v2/SKILL.md) | 分析范围、工作量、成本、风险与价格区间 | 内部文件 `10-报价分析报告.md` |
| [frontend-design](skills/frontend-design/SKILL.md) | 设计并实现前端界面 | 页面、组件和样式代码 |
| [skill-creator](skills/skill-creator/SKILL.md) | 编写、评估和改进 Agent Skills | 技能文件、评估与打包工具 |
| [ai-video-studio-server-bootstrap](skills/ai-video-studio-server-bootstrap/SKILL.md) | 从备份恢复或迁移 AI 图像、视频工作室 | 资产清单、恢复步骤、验证结果 |
| [video-ai-server-deploy](skills/video-ai-server-deploy/SKILL.md) | 在 Linux GPU 服务器部署和排查 ComfyUI 视频生成服务 | 部署、模型选择和服务验证 |

每个技能的运行资源都在自己的目录内。四个报告技能已改为通用名称；报告中的“内部保密”“客户确认”等业务边界保留，它们用于控制交付内容，不是公司水印。视频恢复清单与路径是可替换示例，不包含个人备份、生产配置或模型权重。

## 安装

下载本仓库 ZIP 并解压，或者克隆仓库：

```sh
git clone https://github.com/panyuanj/open-source-skills.git
```

选择需要的完整技能目录，复制到 Codex 的 `~/.codex/skills/` 下。例如 Windows PowerShell：

```powershell
# 在仓库根目录执行。目标已存在时先比较版本，不要直接覆盖。
$skillName = 'company-website-research-report-v2'
$skillDestination = Join-Path $env:USERPROFILE ".codex/skills/$skillName"
if (Test-Path -LiteralPath $skillDestination) { throw '该技能已存在，请先比较版本。' }
New-Item -ItemType Directory -Path $skillDestination -Force | Out-Null
Get-ChildItem -LiteralPath "./skills/$skillName" -Force |
    Copy-Item -Destination $skillDestination -Recurse
```

重启客户端或新开聊天后，用 `$company-website-research-report-v2` 等名称调用。其他兼容 Agent Skills 的客户端，可以按其要求安装同一个完整目录。`skill-creator` 的部分评估工具针对 Claude Code CLI，需要对应客户端和认证；普通技能文档与模板不依赖该 CLI。

## 使用顺序

咨询交付可以依次使用：官网调研 → 业务理解 → 建设方案 → 内部报价分析。每一步接受等价的外部材料，并不强制安装全部技能。报价分析含成本和定价判断，其生成结果应保持内部使用。

AI 视频服务器技能分工：已有备份时使用 `ai-video-studio-server-bootstrap`；全新服务器部署使用 `video-ai-server-deploy`。示例模型、硬件容量与版本不构成兼容性保证，需要在目标服务器上完成实际验证。不会随此仓库安装模型或更改服务器。

## 检查与开发

Python 脚本使用 Python 3.10+。官网抓取器只依赖标准库；验证工具需要 PyYAML：

```sh
python -m pip install -r requirements-dev.txt
python scripts/validate_package.py
python scripts/test_crawler.py
python skills/company-website-research-report-v2/scripts/crawl_company_site.py --help
```

验证包含技能元数据、名称与目录一致性、运行引用文件、公司标记和个人路径检查、许可证，以及 Python 脚本语法。没有真实访问生产服务器、下载模型或调用付费推理。

## 许可证

使用 Apache License 2.0，见 [LICENSE](LICENSE)。第三方技能的许可证和必要版权声明保留在各自目录中，来源及修改说明见 [NOTICE](NOTICE) 和 [CHANGES.md](CHANGES.md)。功能示例里的软件、模型及服务名称用于说明兼容性，不代表其作者对本项目的认可；模型本身适用各发布者的许可证。
