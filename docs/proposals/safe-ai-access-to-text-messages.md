# Safe AI access to text messages

**Ten safety rules for any AI that reads your texts**

| Field | Value |
|---|---|
| Author | Shah Zaib, Calgary, Canada |
| Version | Draft v0.6 (2027-01-02) |
| Status | Open for comment |
| Facts checked | 2027-01-01, using public pages only |
| Licence | CC BY 4.0. You can reuse this if you credit the author. |

These are my own views. They are not the views of my employer.

## The short version

AI tools have started reading people's text messages.

- In August 2026, OpenAI let ChatGPT read and send texts through Apple's Messages app on Macs with an Apple chip [1].
- Claude can also read and send messages through Apple's Messages app on a Mac. It uses an add-on from Anthropic, the company that makes Claude [19].
- In December 2026, Google began testing the same idea. Its Gemini app can now read Google Messages on some Android phones [2].

Each company has its own rules. I found no shared public standard for this. That is the gap. Texts hold login codes and other people's private words. They need shared rules.

This paper offers ten rules. Each rule has a test. I'm asking for two things.

1. **Every AI that reads texts should meet the same rules.** That includes Gemini, ChatGPT and Claude.
2. **Google should let people choose.** The European Union has ordered Google to open Google Messages to other AI assistants by August 2027 [20]. I found nothing that promises this in Canada. Google should offer it here too, and follow these rules.

## Who is left out today

The Gemini test works only in the United States and only in English. It needs a personal Google account and a recent high-end phone. Work accounts are not supported [2].

So a small business owner in Calgary cannot use it. Neither can a company that wants a different AI tool on Android.

Some people use unofficial tools instead. One of them links to your account like a second device. It can read and send all your texts. Its own author warns that Google could limit your account [3].

Google does allow one route for other AI apps. If you make an AI app your phone's default assistant, Google Play's rules let it ask for permission to read your texts [16]. But it has to replace the assistant you use now. Android 17 also blocks most apps from end-to-end encrypted messages [18]. Google's help page says "eligible apps" can still get them if you allow it [25]. It doesn't say which apps are eligible.

Europe is ahead on this. In July 2026, the European Commission ordered Google to open parts of Android to other AI assistants. The order covers reading and writing texts in Google Messages. Google has until August 1, 2027. It can limit this to assistants that pass a certification [20]. Google has appealed [21].

## The gap

AI tools can now read people's texts. But I found no shared rules for what they must do to keep those texts safe.

Google's route for other AI apps shows the problem. The phone's owner says yes, and the app can read texts. That settles who gets in. It leaves four questions open.

- **Which chats?** On Android, I found no way to share some chats and hide the rest.
- **What about login codes?** Android 17 holds some of them back for three hours. For ordinary codes, this covers only apps built for Android 17 [17][22]. Google's page lists the "default SMS assistant app" as an exception [17]. I read that as the default assistant.
- **What about the other person?** The phone's owner said yes. The people who texted them did not.
- **Who checks?** Google Play reviews apps that ask to read texts [16]. The European order lets Google and approved outside bodies certify AI assistants, and Google's draft terms are due by February 1, 2027 [20]. Researchers have also built safety tests for AI agents on phones [23]. I found no public safety test that an AI tool must pass before it reads texts.

Today each company answers these for itself. This paper offers one set of answers. It has ten rules, and each rule has a test. Anyone can use them to check any AI tool that reads texts.

## Why texts need their own rules

1. **They carry login codes.** The Canadian Anti-Fraud Centre says to never share a one-time code with anyone [4]. An AI tool that reads every text would see those codes. In a 2026 study, researchers sent trick emails to AI agents that could read an inbox. Seven of the ten AI models fell for it at least once in 50 tries. They used an emailed code to remove their own spending limit [14]. The study tested email codes. The authors say codes sent by text have the same weakness. A December 2026 study showed it on a phone. Researchers tricked an AI agent into reading a bank login code from a text and sending it to them [24]. This is why rule 4 hides codes from the AI.
2. **Anyone with your number can text you.** A scammer can hide instructions for the AI inside a text. This is called prompt injection. It is the top risk on the 2026 OWASP list for AI applications [5]. In another 2026 study, a group chat member who was not the owner gave orders to an AI agent. It worked in all 15 tests on each of five AI models [15]. The agent treated that message like one from its owner. The chats were on WhatsApp, Telegram and Slack. This is why group chats start as off in rule 2. It is also why rule 6 limits what the AI can do while it reads.
3. **That problem may never be fully solved.** The UK's National Cyber Security Centre has said so [6]. A safe design has to assume that some attacks will get through.
4. **The other person did not agree.** A client texts a business to get help. They did not agree to share that chat with an AI company.

## The ten rules

| # | Rule | How to test it |
|---|---|---|
| 1 | **Off by default.** Turning it on needs the phone's screen lock. A reminder stays visible while it is on. | A new phone shares nothing. Someone without the PIN cannot turn it on. |
| 2 | **Chat by chat.** The user picks which chats the AI can see. Group chats start as off. | A chat that was not picked never shows up in a search. |
| 3 | **Reading and sending are separate.** Permission to read does not include permission to send. | A read-only tool gets an error when it tries to send. |
| 4 | **Codes stay hidden.** One-time codes and security alerts are removed before the AI model sees anything. If the filter is unsure, it hides the whole text. | Run a large set of test codes in many languages. Publish how many get through. |
| 5 | **A person approves every text.** The screen shows the full message and who will get it. There is no "always allow" button. | Nothing sends without a tap on that screen. |
| 6 | **Plan for bad texts.** While the AI is reading texts, it cannot open their links. It cannot pass them to another app without approval. | Security testers send hostile texts. Publish what they were able to do. |
| 7 | **Access ends.** It expires after 90 days unless the user renews it. The user can also stop it with one tap. | Access fails on day 91. It also fails right after the user stops it. |
| 8 | **There is a log.** It shows which AI tool opened which chat and when. It does not copy the message text. | The user can open the log on their phone. |
| 9 | **The data is not kept or reused.** Texts are never used to train AI. Copies are deleted when the user disconnects. | The terms say so. An outside auditor checks. |
| 10 | **No bulk texting.** Each approval sends one text to one existing chat. Contacts cannot be exported. | A request to text 50 people is refused. |

The 90 days is a starting point. I'd welcome a better number.

Rule 5 is stricter than what ChatGPT does today. ChatGPT asks before each send by default. A user can turn that off for a chat. OpenAI warns that this removes the last chance to review a message [1].

## This can be built

Many of the parts already exist.

- **A way to connect.** Android has a feature called AppFunctions. Google describes it as the phone version of MCP, the open standard for connecting AI tools to apps. It is still experimental. Only approved system assistants can use it across apps today [7].
- **A way to spot codes.** Android 15 and later hide one-time codes from most apps that read notifications [8].
- **A way to protect the data.** Google describes this for Gemini. Messages are encrypted on the phone. They are stored in a protected cloud system. The keys stay on the phone. But texts that Gemini pulls into a chat are saved with your Gemini history. Depending on your settings, Google can use them to train AI [9].
- **Rules for outside AI companies.** Google's terms for Workspace tools ban AI training on user data. They also ban keeping it after a tool is disconnected [10]. I found nothing that applies those terms to Google Messages.

The connection could run on the phone or through a protected cloud system. The rules matter more than the method.

## Risks, and what is left after the rules

The ratings are my own judgment. They are not measured.

| Risk | Before | Main rules | After | What is still a problem | Who owns it |
|---|---|---|---|---|---|
| A login code reaches the AI | High | 2, 4 | Medium | No filter catches every code | Phone platform |
| A hidden instruction tricks the AI | High | 3, 5, 6 | Medium | There is no full fix | Phone platform and AI company |
| The other person's privacy is lost | High | 2, 9 | Medium | They still did not agree | User or business |
| Someone else turns it on using your phone | High | 1, 7, 8 | Medium | A partner or relative may know the PIN | Phone platform |
| The AI company leaks or keeps the texts | High | 2, 4, 9 | Medium | Terms can be broken | AI company |
| The user approves without reading | Medium | 5, 10 | Medium | People get used to tapping yes | User |
| The AI gets a summary wrong | Medium | None | Medium | A date or price could be wrong | User |

Five risks go down. None of them go to zero. Two do not change. A business should decide if it can accept what is left before it connects client texts.

## How to roll it out

1. **Read only.** Start with a small test group and no sending.
2. **Drafts.** Let the AI write replies that a person copies and sends.
3. **Sending.** Add it only after the first two stages pass the tests above.

**When to stop:** pause the rollout if a real login code reaches the AI. Also pause it if any text goes out without approval.

## Advice for businesses

- Tell clients that you use AI to help with messages
- Share only the chats you need
- Keep personal chats out
- Check the original text before you act on a date or a price
- Check which privacy law applies to you

Canada's Privacy Commissioner also tells businesses using AI to limit their use of personal, sensitive or confidential information [11]. This is general information. It is not legal advice.

## What I don't know

- I have not built or tested this. It is a proposal.
- Two of the studies [14][15] did not test phone text messages. The third [24] did, on AI agents built into phones. All three are early papers. I found no sign that they have been peer reviewed. The group chat study [15] tested one AI agent. It reports one run of each test. Anyone in the group could message the agent. The study calls that the default setting. The agent's own guide says group access is limited by default [26]. Other tools may do better or worse.
- This paper uses public pages only. These companies may already be working on some of it.
- Google's help pages do not say if Gemini users can pick single chats. I also did not find how they handle login codes, or if every send needs approval [2][9]. The answers may exist somewhere else.
- I did not test the default assistant route. I don't know if any AI app uses it to read texts today.
- News reports say ChatGPT for Android may get text features. I found no release as of December 31, 2026 [12].
- I'm not the first to ask for this. In October 2026, another person asked OpenAI for a Google Messages link. They also asked to choose which chats it can read, and to approve each message before it is sent [13]. My aim is to add a full set of rules, each with a test.

If I got something wrong, please open an issue in this repository. I'll fix it and credit you.

## Questions I'd like help with

1. Should the other person in the chat see a notice when AI is in use?
2. What miss rate for login codes is low enough to launch?
3. Who should run the outside audit in rule 9?

## Why I wrote this

My career has been in regulated industries. I have worked in energy, agriculture and financial services. That work taught me to ask what could go wrong and who owns the risk. My studies gave me the foundation in security and privacy.

AI tools are starting to do more for us. This paper brings my work and my studies together. It is not academic research. It is a practical proposal.

The ten rules use the same principles as [Data Governance OS](https://github.com/ShahUAlberta/data-governance-os), my open guide to running data governance. Limit the access. Keep a person in charge. Keep a record.

## About the author

Shah Zaib works in Canadian financial services. His background is in data governance and risk. He has a master's degree in information security and privacy. In 2025, he and Harshad Krishnaraj won the Canada School of Public Service's [National Student Paper Competition](https://www.csps-efpc.gc.ca/video/nspc/student-12th-edition-eng.aspx) for a paper on protecting Canadian seniors from cyber fraud. He leads Data Governance OS, which has a related [standard for AI tools and data](https://github.com/ShahUAlberta/data-governance-os/blob/main/docs/02-define/standards/STD-AIM-02-ai-tool-data-use.md).

I used an AI tool, Claude, to help research and write this. I'm responsible for what it says.

**How to credit this work:** Shah Zaib, "Safe AI access to text messages", Data Governance OS, draft v0.6, January 2, 2027.

## Sources

1. OpenAI, [Plugins: Use Apple Messages](https://learn.chatgpt.com/docs/plugins). Release date from [Implicator](https://www.implicator.ai/chatgpt-apple-messages-imessage-sms-rcs-mac/), August 2026
2. Google, [Manage messages and get personalized answers from Google Messages in Android beta](https://support.google.com/gemini/answer/19072376). Launch reported by [9to5Google](https://9to5google.com/2026/12/22/gemini-integration-google-messages-android/), December 18, 2026, updated December 22
3. [textbridge](https://github.com/ksimonelli/textbridge), community project
4. Canadian Anti-Fraud Centre, [Securing your online accounts: protect your one-time passcodes](https://antifraudcentre-centreantifraude.ca/features-vedette/2026/04/one-time-passcodes-codes-usage-unique-eng.htm), April 2026
5. Dan Kaplan, Aembit, reposted by the Cloud Security Alliance, [The OWASP Top 10 for LLM Applications (2026)](https://cloudsecurityalliance.org/blog/2026/10/21/the-owasp-top-10-for-llm-applications-2026-what-changed-and-why-it-matters), October 21, 2026
6. UK National Cyber Security Centre, [Mistaking AI vulnerability could lead to large-scale breaches](https://www.ncsc.gov.uk/sites/default/files/pdfs/news/mistaking-ai-vulnerability-could-lead-to-large-scale-breaches.pdf), December 10, 2025
7. Android Developers, [Overview of AppFunctions](https://developer.android.com/ai/appfunctions)
8. Google Security Blog, [I/O 2024: What's new in Android security and privacy](https://security.googleblog.com/2024/05/io-2024-whats-new-in-android-security.html), May 15, 2024
9. Google, [Gemini Apps Privacy Hub](https://support.google.com/gemini/answer/13594961)
10. Google, [Workspace AI Tools Addendum](https://workspace.google.com/terms/ai-tools/), last modified December 21, 2026
11. Office of the Privacy Commissioner of Canada, [AI, privacy, and your business](https://www.priv.gc.ca/en/privacy-topics/technology/artificial-intelligence/ai_business/), modified December 2, 2026
12. Android Headlines, [ChatGPT could soon control your Android calls and SMS](https://www.androidheadlines.com/2026/11/chatgpt-could-soon-control-your-android-calls-sms-and-music-playback-without-opening-the-app.html), November 2026
13. OpenAI Developer Community, [Google Messages integration for Android](https://community.openai.com/t/google-messages-integration-for-android/1404057), October 7, 2026
14. Breckenridge and others, [I-HITL: Inalienable Human-in-the-Loop](https://arxiv.org/abs/2610.35835), October 2026, version 4 from December 2026
15. Zhao, Bhaskar and Dobriban, [LivePI: More Realistic Benchmarking of Agents Against Indirect Prompt Injection](https://arxiv.org/abs/2605.17986), May 2026, version 3 from June 2026
16. Google Play, [Use of SMS or Call Log permission groups](https://support.google.com/googleplay/android-developer/answer/10208820)
17. Android Developers, [Android 17 behavior changes: SMS OTP protection](https://developer.android.com/about/versions/17/behavior-changes-all)
18. Android Developers, [Android 17 features and changes list](https://developer.android.com/about/versions/17/summary)
19. Anthropic, Claude Academy, [Turn text threads to researched notes](https://academy.claude.com/use-cases/turn-text-threads-to-researched-notes)
20. European Commission, [Case DMA.100220, decision, Annex, paragraphs 50, 55, 59, 127 to 129 and 136](https://ec.europa.eu/competition/digital_markets_act/cases/202642/DMA_100220_2733.pdf), July 16, 2026
21. Macfarlanes, [The price of being a gatekeeper](https://www.macfarlanes.com/insights/102o6q9/the-price-of-being-a-gatekeeper-googles-dma-fight-over-ai-interoperability-and/), on Google's appeal, case [T-639/26](https://eur-lex.europa.eu/eli/C/2026/5907/oj/eng)
22. Android Developers, [OTP protection for standard SMS messages](https://developer.android.com/about/versions/17/behavior-changes-17)
23. For example, [MobileWorld-Safety: Benchmarking Safe and Compliant Mobile-Use Agents](https://arxiv.org/abs/2612.07271), December 2026
24. Shi, Qu, Xiao and Lu, [Security of Mobile AI Agents](https://arxiv.org/abs/2612.40648), December 24, 2026
25. Google, [Control message storage and access](https://support.google.com/messages/answer/10252674)
26. OpenClaw, [Groups](https://github.com/openclaw/openclaw/blob/v2026.3.24/docs/channels/groups.md), version 2026.3.24, the version that study 15 tested

## Changes

- **v0.6 (2027-01-02):** Checked the facts and sources again. Corrected the court case number, a dead link, who can certify AI assistants in Europe, the group chat default in one study, and two lines on what I could not find. The rules and risk ratings did not change.
- **v0.5 (2026-12-31):** Checked every claim and source again. Added the European Union order on Android, Claude on a Mac, a study that used phone texts, and how Google can use texts shared with Gemini. Corrected the login code delay, the Privacy Commissioner's advice and the 2025 award. The rules and risk ratings did not change.
- **v0.4 (2026-12-31):** Corrected the claim that other AI tools have no official way to read Google Messages. The phone's default assistant app can ask for permission. Added a section on the gap this paper fills. The rules and risk ratings did not change.
- **v0.3 (2026-12-31):** Added two 2026 studies that support rules 2, 4 and 6, and what they did not test. The rules and risk ratings did not change.
- **v0.2 (2026-12-31):** Added the Gemini and ChatGPT launches, which v0.1 missed. Corrected the claim that safety checks must run on the phone. Made the rules for codes, hidden instructions and approvals stronger. Added risks, rollout stages and limits. Added why I wrote this and how the rules relate to Data Governance OS.
- **v0.1 (2026-12-31):** First version.
