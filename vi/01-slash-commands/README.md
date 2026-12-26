<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../resources/logos/claude-howto-logo-dark.svg">
  <img alt="Claude How To" src="../../resources/logos/claude-howto-logo.svg">
</picture>

# Lệnh Slash

## Tổng Quan

Lệnh slash là các lối tắt để điều khiển hành vi của Claude trong một phiên tương tác. Chúng có một số loại:

- **Lệnh được tích hợp sẵn**: Được cung cấp bởi Claude Code (`/help`, `/clear`, `/model`)
- **Skills**: Các lệnh do người dùng định nghĩa được tạo dưới dạng file `SKILL.md` (`/optimize`, `/pr`)
- **Lệnh plugin**: Các lệnh từ plugins đã cài đặt (`/frontend-design:frontend-design`)
- **MCP prompts**: Các lệnh từ MCP servers (`/mcp__github__list_prs`)

> **Lưu ý**: Lệnh slash tùy chỉnh đã được hợp nhất vào skills. Files trong `.claude/commands/` vẫn hoạt động, nhưng skills (`.claude/skills/`) hiện là cách tiếp cận được khuyến nghị. Cả hai đều tạo ra các lối tắt `/command-name`. Xem [Hướng Dẫn Skills](../03-skills/) để có tài liệu tham khảo đầy đủ.

## Tham Khảo Lệnh Tích Hợp Sẵn

Lệnh tích hợp sẵn là các lối tắt cho các hành động phổ biến. Có **60+ lệnh tích hợp sẵn** và **khoảng 20 skills được gói** sẵn. Gõ `/` trong Claude Code để xem danh sách đầy đủ, hoặc gõ `/` theo sau bởi bất kỳ chữ cái nào để lọc.

| Lệnh | Mục Đích |
|---------|---------|
| `/access` | Mở danh sách chỉ đọc gồm các chương trình xác minh mà tài khoản claude.ai của bạn tham gia, chẳng hạn như Cyber Verification Program. Cần gói đăng ký Claude |
| `/add-dir <path>` | Thêm thư mục làm việc |
| `/agents` | Không còn là lệnh hoạt động: trình hướng dẫn tương tác đã bị gỡ bỏ ở v2.1.198, và từ v2.1.281 `/agents` không còn xuất hiện trong menu `/` hay `/help` — gõ lệnh này chỉ giải thích trình hướng dẫn đã được chuyển đi đâu. Hãy yêu cầu Claude tạo hoặc quản lý subagent, hoặc chỉnh sửa trực tiếp các tệp trong `.claude/agents/` |
| `/branch [name]` | Chuyển sang một bản sao của cuộc hội thoại tại thời điểm này, giữ nguyên bản gốc (quay lại bằng `/resume`) |
| `/fork [prompt]` | Sao chép cuộc hội thoại hiện tại thành một **phiên nền** mới và bạn vẫn tiếp tục ở đây; từ thời điểm đó hai phiên độc lập nhau và bản sao có dòng riêng trong `claude agents` (v2.1.212+) |
| `/subtask <task>` | Spawn một **subagent được fork** kế thừa toàn bộ cuộc hội thoại và làm việc trên tác vụ trong khi bạn tiếp tục; kết quả trả về cuộc hội thoại này khi hoàn thành (v2.1.212+) |
| `/btw <question>` | Câu hỏi phụ không thêm vào lịch sử |
| `/chrome` | Cấu hình tích hợp trình duyệt Chrome |
| `/clear` | Xóa cuộc hội thoại (bí danh: `/reset`, `/new`) |
| `/color [color\|default]` | Đặt màu thanh prompt |
| `/compact [instructions]` | Nén cuộc hội thoại với hướng dẫn tập trung tùy chọn |
| `/config` | Mở Cài Đặt (bí danh: `/settings`) |
| `/context` | Trực quan hóa việc sử dụng bối cảnh dưới dạng lưới màu |
| `/copy [N]` | Sao chép phản hồi trợ lý vào clipboard; `w` ghi vào file |
| `/cost` | Hiển thị thống kê sử dụng token |
| `/desktop` | Tiếp tục trong ứng dụng Desktop (bí danh: `/app`). Với gói đăng ký Claude, lệnh này lưu phiên của bạn, mở phiên đó trong ứng dụng rồi thoát. Với tài khoản Claude Console hoặc API key, nó hỏi bạn muốn mở gì trong ứng dụng, chẳng hạn một bản sao của phiên hoặc một phiên mới; cách này cần v2.1.347 trở lên (hoặc v2.1.339 trở lên khi bật việc lấy feature flag) và không khả dụng qua một LLM gateway. Lệnh này không khả dụng trên nhà cung cấp bên thứ ba hoặc trong phiên Claude apps gateway ([tài liệu Desktop](https://code.claude.com/docs/en/desktop#coming-from-the-cli)) |
| `/diff` | Trình xem diff tương tác cho các thay đổi chưa commit |
| `/doctor` | Chẩn đoán tình trạng cài đặt |
| `/effort [low\|medium\|high\|xhigh\|max\|auto\|ultracode [on\|off]]` | Đặt mức effort (nỗ lực) bằng thanh trượt tương tác dùng phím mũi tên. Các mức: `low` → `medium` → `high` → `xhigh` (mới trong v2.1.111) → `max`. Mặc định là `medium` trên Opus 5.5 trở lên (Opus 5.6 là mô hình mặc định trên hầu hết các gói và nhà cung cấp từ v2.1.354), Sonnet 5.5 trở lên, Haiku 5.5 và Fable 5.2, `high` trên Fable 5.1, Fable 5, Opus 5, Sonnet 5 và Opus 4.8, và `xhigh` trên Opus 4.7; `xhigh` cần Fable 5.2, Fable 5.1, Fable 5, Opus 5.5 trở lên, Sonnet 5.5 trở lên, Haiku 5.5, Opus 5, Sonnet 5, Opus 4.8 hoặc Opus 4.7; `max` hoạt động trên Fable 5.2, Fable 5.1, Fable 5, Opus 5.5 trở lên, Sonnet 5.5 trở lên, Haiku 5.5, Opus 5, Sonnet 5, Opus 4.8/4.7/4.6 và Sonnet 4.6. Một mức được lưu trước khi `/effort` chuyển sang lưu theo từng mô hình không áp dụng cho các mô hình mới phát hành như Opus 5.5 (v2.1.280), và một mức bạn đã lưu cho Opus 5.5 hoặc Sonnet 5.5 không được chuyển sang Opus 5.6 hoặc Sonnet 5.6 (v2.1.354, changelog). Để tăng hoặc giảm một mức chỉ trong phiên hiện tại, nhấn `Shift+Up` hoặc `Shift+Down`, hoặc `Ctrl+X` rồi `=` hoặc `-` ([yêu cầu](https://code.claude.com/docs/en/model-config#change-the-effort-level-with-keyboard-shortcuts)). Thanh trượt còn có nút bật/tắt **Ultracode** (Tab, hoặc `/effort ultracode [on\|off]`) — đây không phải một mức effort của mô hình: nó khiến Claude điều phối các workflow động ở bất kỳ mức effort nào mà phiên đang chạy. Từ v2.1.284, nó không còn ép `xhigh` và vẫn bật khi bạn đổi mức; `/effort ultracode` kéo dài trong phiên, còn cài đặt `ultracode` giữ nó bật lâu dài. Nếu bạn chạy lệnh khi Claude đang làm việc, mức mới bắt đầu từ tin nhắn tiếp theo của bạn; để đổi ngay trong lượt hiện tại, hãy xếp hàng một tin nhắn (chẳng hạn `keep going`) trong lúc Claude đang chạy các lời gọi công cụ |
| `/exit` | Thoát khỏi REPL (bí danh: `/quit`) |
| `/export [filename]` | Xuất cuộc hội thoại hiện tại sang file hoặc clipboard |
| `/extra-usage` | Cấu hình sử dụng thêm cho giới hạn tốc độ |
| `/fast [on\|off]` | Bật/tắt chế độ nhanh |
| `/feedback` | Gửi phản hồi |
| `/help` | Hiển thị trợ giúp |
| `/hooks` | Xem cấu hình hooks |
| `/ide` | Quản lý tích hợp IDE |
| `/init` | Khởi tạo `CLAUDE.md`. Đặt `CLAUDE_CODE_NEW_INIT=1` cho quy trình tương tác |
| `/insights` | Tạo báo cáo phân tích phiên |
| `/install-github-app` | Thiết lập ứng dụng GitHub Actions |
| `/install-slack-app` | Cài đặt ứng dụng Slack |
| `/keybindings` | Mở cấu hình keybindings |
| `/login` | Chuyển đổi tài khoản Anthropic |
| `/logout` | Đăng xuất khỏi tài khoản Anthropic của bạn |
| `/mcp` | Quản lý MCP servers và OAuth |
| `/memory` | Chỉnh sửa `CLAUDE.md`, bật/tắt auto-memory |
| `/mobile` | Mã QR cho ứng dụng di động (bí danh: `/ios`, `/android`) |
| `/model [model]` | Chọn mô hình với mũi tên trái/phải cho nỗ lực. Từ v2.1.336, bộ chọn không liệt kê các mô hình đã ngừng hoạt động (retired), trừ mô hình đang dùng, và từ v2.1.339 nó liệt kê Haiku 5.5 trên Bedrock, Vertex và Foundry (cả hai đều lấy từ changelog; ở đó bí danh `haiku` vẫn phân giải thành Haiku 4.5, theo tài liệu cấu hình mô hình). Từ v2.1.345, trên Bedrock và Vertex, bộ chọn còn liệt kê các phiên bản cũ hơn phiên bản bạn ghim bằng một cài đặt như `ANTHROPIC_DEFAULT_OPUS_MODEL` (dùng `modelPicker` để đặt danh sách của riêng bạn), và trên Bedrock, Vertex và Foundry, nó không còn để bạn ở lại một mô hình mà tài khoản của bạn không dùng được, hay ẩn các phiên bản khác của mô hình bạn đang dùng (changelog). |
| `/output-style [name]` | Liệt kê và chuyển đổi output style (được thêm lại ở v2.1.269 sau khi bị xóa ở v2.1.91). Không có tham số thì lệnh liệt kê các style và đánh dấu style hiện tại. Hoạt động trong phiên headless và Remote Control; lựa chọn được lưu vào `.claude/settings.local.json` |
| `/passes` | Chia sẻ tuần miễn phí Claude Code |
| `/permissions` | Xem/cập nhật quyền (bí danh: `/allowed-tools`) |
| `/plan [description]` | Nhập chế độ lập kế hoạch |
| `/plugin` | Quản lý plugins |
| `/powerup` | Khám phá tính năng thông qua các bài học tương tác với demo hoạt hình |
| `/privacy-settings` | Cài đặt quyền riêng tư (chỉ Pro/Max/Ultra) |
| `/changelog` | Duyệt và tìm kiếm ghi chú phát hành (release notes) của từng phiên bản (v2.1.345+). Bí danh: `/release-notes`, tên cũ của lệnh này |
| `/reload-plugins` | Tải lại các plugins hoạt động. Từ v2.1.221, hầu hết các lần cài đặt đều kích hoạt ngay, nên chỉ cần lệnh này khi bản tóm tắt cài đặt hiển thị `Run /reload-plugins to activate.` Với plugin được cài từ shell, [tài liệu cài đặt plugin](https://code.claude.com/docs/en/plugins/install#install-from-your-shell) ghi rằng hãy khởi động một phiên mới hoặc chạy `/reload-plugins` trong một phiên đang mở; changelog v2.1.339 ghi rằng các phiên đang mở giờ tự tải các plugin mới được cài. |
| `/remote-control` | Điều khiển từ xa từ claude.ai (bí danh: `/rc`). [Tài liệu Remote Control](https://code.claude.com/docs/en/remote-control#start-a-remote-control-session) cho biết tên bạn truyền vào, như `/remote-control My Project`, sẽ đặt tiêu đề phiên; changelog v2.1.347 cho biết `/remote-control <message>` bật Remote Control và gửi tin nhắn đó tới Claude, `/rename` đặt tên phiên, và `/remote-control off` tắt nó |
| `/remote-env` | Cấu hình môi trường từ xa mặc định |
| `/rename [name]` | Đổi tên phiên |
| `/resume [session]` | Tiếp tục cuộc hội thoại (bí danh: `/continue`) |
| `/review [low\|medium\|high\|xhigh\|max\|ultra] [--fix] [--comment] [pr#\|branch\|path]` | Bí danh của `/code-review` (v2.1.223): review diff hiện tại, hoặc số PR, nhánh, hay đường dẫn bạn truyền vào — ví dụ `/review 1234`. Nhận cùng các mức effort và flags. Nếu không chỉ định mức, nó dùng lại mức `low`–`max` bạn đã gõ lần trước |
| `/rewind` | Quay lại cuộc hội thoại và/hoặc code (bí danh: `/checkpoint`) |
| `/sandbox` | Bật/tắt chế độ sandbox |
| `/schedule [description]` | Tạo/quản lý các tác vụ định kỳ |
| `/security-review` | Phân tích nhánh để tìm lỗ hổng bảo mật |
| `/skills` | Liệt kê các skills có sẵn |
| `/stats` | Trực quan hóa việc sử dụng hàng ngày, các phiên, chuỗi ngày |
| `/stickers` | Kiểm tra xem sticker Claude Code có sẵn không |
| `/status` | Hiển thị phiên bản, mô hình, tài khoản |
| `/statusline` | Cấu hình dòng trạng thái |
| `/tasks` | Liệt kê/quản lý các tác vụ nền. Từ v2.1.329, lệnh này còn liệt kê các tác vụ theo lịch của phiên này, các lần đánh thức (wakeup) của `/loop`, mục tiêu (goal) và các fork của cuộc hội thoại này, và `x` dừng một mục sau khi hỏi xác nhận (lấy từ changelog; tài liệu tham chiếu lệnh chưa liệt kê các mục này) |
| `/terminal-setup` | Cấu hình terminal keybindings |
| `/theme` | Thay đổi chủ đề màu |
| `/upgrade` | Mở trang nâng cấp cho tier cao hơn |
| `/voice` | Bật/tắt nhập liệu giọng nói push-to-talk |

### Skills Được Gói Sẵn

Những skills này được gửi kèm với Claude Code và được gọi như lệnh slash:

| Skill | Mục Đích |
|-------|---------|
| `/batch <instruction>` | Điều phối các thay đổi song song quy mô lớn sử dụng worktrees |
| `/claude-api` | Tải tài liệu tham khảo Claude API cho ngôn ngữ dự án |
| `/debug [description]` | Bật ghi log debug |
| `/loop [interval] [prompt]` | Chạy prompt lặp lại trên khoảng thời gian |
| `/eval-builder [question]` | Kiểm thử `/code-review` trên các lỗi trong quá khứ của repository của bạn và tinh chỉnh `REVIEW.md` dựa trên kết quả, hoặc kiểm thử một bộ phân loại tùy chỉnh (custom classifier) của Claude Approvals. Đang ở giai đoạn public beta. Yêu cầu đăng nhập bằng gói đăng ký Claude, Claude Code v2.1.346 trở lên, và việc lấy feature flag, theo [tài liệu eval-builder](https://code.claude.com/docs/en/eval-builder); changelog v2.1.347 ghi `/eval-builder` là được thêm vào trong bản phát hành đó (beta trên các gói Claude trả phí) |
| `/simplify [focus]` | Review các file đã thay đổi để kiểm tra chất lượng code |

### Lệnh Đã Lỗi Thời

| Lệnh | Trạng Thái |
|---------|--------|
| `/pr-comments` | Đã xóa trong v2.1.91 — hỏi Claude trực tiếp để xem bình luận PR |
| `/vim` | Đã xóa trong v2.1.92 — sử dụng /config → Editor mode |
| `/design consent`, `/design revoke`, `/design-login` | Đã xóa trong v2.1.349 — Claude Design độc lập đã đóng cửa, và `/design-sync` không còn cần đến chúng |
| `/advisor` | Đã ngừng hỗ trợ (deprecated). Lệnh tắt vào ngày 5 tháng 1 năm 2027 (UTC) với gói đăng ký Claude và tài khoản Console. Lệnh tắt vào ngày 20 tháng 1 năm 2027 (UTC) với các tổ chức Enterprise thanh toán qua AWS Marketplace, và với Claude Platform on AWS và Claude Models on Google Cloud (Anthropic managed) trên v2.1.353+. [Tài liệu advisor](https://code.claude.com/docs/en/advisor) khuyên bạn chọn một mô hình mạnh bằng `/model` thay thế. Để tiếp tục dùng advisor sau khi nó tắt, đặt `CLAUDE_CODE_ENABLE_DEPRECATED_ADVISOR=1` (v2.1.353+) rồi khởi động lại Claude Code |

### Thay Đổi Gần Đây

- `/fork` và `/subtask` hoán đổi vai trò trong **v2.1.212**. `/fork` giờ sao chép cuộc hội thoại thành một phiên nền độc lập mới; hành vi subagent-được-fork mà nó từng có đã chuyển sang lệnh mới `/subtask`. Lịch sử: `/fork` là bí danh của `/branch` từ v2.1.77 đến v2.1.161; từ v2.1.161 đến v2.1.211 nó khởi chạy một subagent được fork (việc mà `/subtask` làm bây giờ). Khi tắt agent view, `/subtask` không khả dụng và `/fork` giữ hành vi subagent-được-fork
- `/output-style` đã lỗi thời (v2.1.73) và bị xóa (v2.1.91), sau đó **được thêm lại ở v2.1.269** — nó là lệnh còn hoạt động trở lại trong v2.1.278, và chạy được trong phiên headless lẫn Remote Control. Output styles cũng vẫn có sẵn qua `/config` → Output style hoặc setting `outputStyle`; các bản tích hợp sẵn là Default, Proactive, Explanatory, Learning, và Concise (thêm ở v2.1.237)
- `/review` trở thành bí danh đầy đủ của `/code-review` — cùng target, mức effort và flags (v2.1.223). Lịch sử: ban đầu nó chuyển sang engine `/code-review medium` trong v2.1.186 nhưng vẫn chỉ dùng cho PR
- `/effort` có thêm thanh trượt tương tác dùng phím mũi tên và mức `xhigh` mới nằm giữa `high` và `max`; effort mặc định được nâng lên `xhigh` cho các gói dùng Opus 4.7 (v2.1.111). Trên Opus 4.8, mặc định là `high` (v2.1.154); Opus 5 cũng mặc định là `high` (v2.1.219); Opus 5.5 trở lên mặc định là `medium`
- Lệnh `/voice` được thêm cho nhập liệu giọng nói push-to-talk
- Lệnh `/schedule` được thêm để tạo/quản lý các tác vụ định kỳ
- Lệnh `/color` được thêm để tùy chỉnh thanh prompt
- `/pr-comments` đã xóa trong v2.1.91 — hỏi Claude trực tiếp để xem bình luận PR
- `/vim` đã xóa trong v2.1.92 — sử dụng /config → Editor mode thay thế
- `/ultraplan` đã bị gỡ bỏ trong v2.1.222 — hãy dùng plan mode thay thế
- `/powerup` được thêm để học tính năng tương tác
- `/sandbox` được thêm để bật/tắt chế độ sandbox
- Bộ chọn `/model` hiện hiển thị nhãn dễ đọc cho con người (ví dụ: "Sonnet 4.6") thay vì ID mô hình thô
- `/resume` hỗ trợ bí danh `/continue`
- MCP prompts có sẵn dưới dạng các lệnh `/mcp__<server>__<prompt>` (xem [MCP Prompts dưới dạng Lệnh](#mcp-prompts-dưới-dạng-lệnh))
- `/schedule`, các lời nhắc quyền và đề xuất cloud của `/loop` ghi "cloud scheduled task" thay vì "routine" hay "cloud schedule"; `/routines` vẫn hoạt động (v2.1.332)
- `/model` có thêm ô tìm kiếm khi danh sách có hơn 25 mô hình, khớp theo tên và ID mô hình; nhấn ↓ để dùng `s` và các phím số (v2.1.334)
- `/desktop` và `claude --desktop` hoạt động trên máy tính Windows Arm64 (v2.1.334) và trên desktop Linux (v2.1.335)
- Tab hoàn thành đối số của `/model`, `/effort`, `/mcp`, `/advisor`, `/tui` và `/color`; trong các lệnh này và trong menu `/plugin` và `/config`, Enter chạy nội dung bạn đã gõ trừ khi bạn dùng phím mũi tên để chọn một hàng (v2.1.335)
- `/mcp enable` và `/mcp disable` khi không có tên server sẽ mở màn hình MCP trong terminal; gõ `all` để thay đổi mọi server (v2.1.335)
- `/plugin install` nhận một địa chỉ git trong phiên terminal — một `owner/repo` của GitHub, một URL clone `https://` không có tên người dùng, hoặc một địa chỉ `git@` — và cài đặt mà không có bước xác nhận, vì vậy hãy đọc mã nguồn của plugin trước (v2.1.337); gõ `/plugin install <plugin>@<marketplace>`, hoặc chọn plugin từ danh sách gợi ý của lệnh, sẽ cài đặt ở phạm vi user mà không có bước xác nhận (v2.1.339)
- `/release-notes` giờ là `/changelog`, lệnh này hiển thị những điểm mới kể từ lần cập nhật gần nhất của bạn và có thể tìm kiếm được; tên cũ vẫn hoạt động (v2.1.345)

## Lệnh Tùy Chỉnh (Hiện Là Skills)

Lệnh slash tùy chỉnh đã được **hợp nhất vào skills**. Cả hai cách tiếp cận đều tạo ra các lệnh bạn có thể gọi với `/command-name`:

| Cách Tiếp Cận | Vị Trí | Trạng Thái |
|----------|----------|--------|
| **Skills (Khuyến Nghị)** | `.claude/skills/<name>/SKILL.md` | Tiêu chuẩn hiện tại |
| **Lệnh Legacy** | `.claude/commands/<name>.md` | Vẫn hoạt động |

Nếu một skill và một lệnh chia sẻ cùng tên, **skill sẽ được ưu tiên**. Ví dụ, khi cả `.claude/commands/review.md` và `.claude/skills/review/SKILL.md` tồn tại, phiên bản skill sẽ được sử dụng.

### Đường Dẫn Chuyển Đổi

Files `.claude/commands/` hiện tại của bạn tiếp tục hoạt động mà không cần thay đổi. Để chuyển đổi sang skills:

**Trước (Lệnh):**
```
.claude/commands/optimize.md
```

**Sau (Skill):**
```
.claude/skills/optimize/SKILL.md
```

### Tại Sao Skills?

Skills cung cấp các tính năng bổ sung so với lệnh legacy:

- **Cấu trúc thư mục**: Gói scripts, templates, và files tham khảo
- **Tự động gọi**: Claude có thể kích hoạt skills tự động khi có liên quan
- **Kiểm soát gọi**: Chọn liệu người dùng, Claude, hoặc cả hai có thể gọi
- **Thực thi tác nhân con**: Chạy skills trong các bối cảnh cô lập với `context: fork`
- **Tiết lộ từng bước**: Tải các files bổ sung chỉ khi cần thiết

### Tạo Một Lệnh Tùy Chỉnh dưới dạng Skill

Tạo một thư mục với file `SKILL.md`:

```bash
mkdir -p .claude/skills/my-command
```

**File:** `.claude/skills/my-command/SKILL.md`

```yaml
---
name: my-command
description: Lệnh này làm gì và khi nào sử dụng
---

# My Command

Hướng dẫn cho Claude để theo khi lệnh này được gọi.

1. Bước đầu tiên
2. Bước thứ hai
3. Bước thứ ba
```

### Tham Khảo Frontmatter

| Trường | Mục Đích | Mặc Định |
|-------|---------|---------|
| `name` | Tên lệnh (trở thành `/name`) | Tên thư mục |
| `description` | Mô tả ngắn (giúp Claude biết khi nào sử dụng) | Dòng không trống đầu tiên |
| `argument-hint` | Các đối số mong đợi cho tự động hoàn thành | Không có |
| `allowed-tools` | Các công cụ lệnh có thể sử dụng mà không cần quyền | Kế thừa |
| `model` | Mô hình cụ thể để sử dụng | Kế thừa |
| `disable-model-invocation` | Nếu `true`, chỉ người dùng có thể gọi (không phải Claude) | `false` |
| `user-invocable` | Nếu `false`, ẩn từ menu `/` | `true` |
| `context` | Đặt thành `fork` để chạy trong tác nhân con cô lập | Không có |
| `agent` | Loại tác nhân khi sử dụng `context: fork` | `general-purpose` |
| `hooks` | Hooks được đăng ký khi skill chạy (mọi sự kiện hook; chúng vẫn hoạt động trong suốt phần còn lại của phiên) | Không có |

### Đối Số

Lệnh có thể nhận đối số:

**Tất cả đối số với `$ARGUMENTS`:**

```yaml
---
name: fix-issue
description: Fix a GitHub issue by number
---

Fix issue #$ARGUMENTS following our coding standards
```

Cách sử dụng: `/fix-issue 123` → `$ARGUMENTS` trở thành "123"

**Đối số riêng lẻ với `$0`, `$1`, v.v.:**

```yaml
---
name: review-pr
description: Review a PR with priority
---

Review PR #$0 with priority $1
```

Cách sử dụng: `/review-pr 456 high` → `$0`="456", `$1`="high"

Từ v2.1.347, `$N` chỉ là một chữ số, nên hãy dùng `$ARGUMENTS[10]` cho đối số thứ mười một trở đi. Một `$N` viết ngay sau một hoặc hai chữ cái in hoa, như `ID$1`, được giữ nguyên, nên hãy dùng `$ARGUMENTS[1]` ở đó (changelog). Xem [Thay Thế Chuỗi](../03-skills/README.md#thay-thế-chuỗi).

### Bối Cảnh Động Với Lệnh Shell

Thực thi các lệnh bash trước prompt sử dụng `` !`command` ``:

> **Lưu ý (v2.1.299)**: Hooks `UserPromptSubmit` chạy trước khi lệnh được mở rộng, nên một hook chặn prompt cũng sẽ ngăn các lệnh `!` này chạy.

```yaml
---
name: commit
description: Create a git commit with context
allowed-tools: Bash(git *)
---

## Context

- Current git status: !`git status`
- Current git diff: !`git diff HEAD`
- Current branch: !`git branch --show-current`
- Recent commits: !`git log --oneline -5`

## Your task

Based on the above changes, create a single git commit.
```

### Tham Chiếu File

Bao gồm nội dung file sử dụng `@`:

```markdown
Review the implementation in @src/utils/helpers.js
Compare @src/old-version.js with @src/new-version.js
```

Từ v2.1.354, `@` bỏ qua một số symlink dẫn ra ngoài dự án. Để đính kèm một symlink như vậy, hãy thêm một quy tắc allow `Read` cho file mà nó dẫn tới (changelog).

## Lệnh Plugin

Plugins có thể cung cấp các lệnh tùy chỉnh:

```
/plugin-name:command-name
```

Hoặc đơn giản là `/command-name` khi không có xung đột tên.

**Ví dụ:**
```bash
/frontend-design:frontend-design
/commit-commands:commit
```

## MCP Prompts dưới dạng Lệnh

MCP servers có thể expose prompts dưới dạng lệnh slash:

```
/mcp__<server-name>__<prompt-name> [arguments]
```

**Ví dụ:**
```bash
/mcp__github__list_prs
/mcp__github__pr_review 456
/mcp__jira__create_issue "Bug title" high
```

### Cú Pháp Quyền MCP

Kiểm soát quyền truy cập MCP server trong quyền:

- `mcp__github` - Truy cập toàn bộ MCP server GitHub
- `mcp__github__*` - Truy cập wildcard cho tất cả công cụ
- `mcp__github__get_issue` - Truy cập công cụ cụ thể

> **v2.1.299+:** Một quy tắc chỉ áp dụng cho server mà nó nêu tên — `mcp__github` không còn khớp với server tên `github__x` hoặc `github_`. Với server có tên đã chuẩn hóa chứa `__`, hãy viết `mcp__<toàn bộ tên đã chuẩn hóa>__*` (điều này cũng áp dụng cho danh sách `tools:` của subagent).

## Kiến Trúc Lệnh

```mermaid
graph TD
    A["User Input: /command-name"] --> B{"Command Type?"}
    B -->|Built-in| C["Execute Built-in"]
    B -->|Skill| D["Load SKILL.md"]
    B -->|Plugin| E["Load Plugin Command"]
    B -->|MCP| F["Execute MCP Prompt"]

    D --> G["Parse Frontmatter"]
    G --> H["Substitute Variables"]
    H --> I["Execute Shell Commands"]
    I --> J["Send to Claude"]
    J --> K["Return Results"]
```

## Vòng Đời Lệnh

```mermaid
sequenceDiagram
    participant User
    participant Claude as Claude Code
    participant FS as File System
    participant CLI as Shell/Bash

    User->>Claude: Types /optimize
    Claude->>FS: Searches .claude/skills/ and .claude/commands/
    FS-->>Claude: Returns optimize/SKILL.md
    Claude->>Claude: Parses frontmatter
    Claude->>CLI: Executes !`command` substitutions
    CLI-->>Claude: Command outputs
    Claude->>Claude: Substitutes $ARGUMENTS
    Claude->>User: Processes prompt
    Claude->>User: Returns results
```

## Các Lệnh Có Sẵn trong Thư Mục Này

Các lệnh ví dụ này có thể được cài đặt dưới dạng skills hoặc lệnh legacy.

### 1. `/optimize` - Tối Ưu Hóa Code

Phân tích code để tìm các vấn đề hiệu suất, rò rỉ bộ nhớ, và cơ hội tối ưu hóa.

**Cách sử dụng:**
```
/optimize
[Paste your code]
```

### 2. `/pr` - Chuẩn Bị Pull Request

Hướng dẫn qua danh sách kiểm tra chuẩn bị PR bao gồm linting, testing, và định dạng commit.

**Cách sử dụng:**
```
/pr
```

**Ảnh chụp màn hình:**
![/pr](pr-slash-command.png)

### 3. `/generate-api-docs` - Trình Tạo Tài Liệu API

Tạo tài liệu API toàn diện từ mã nguồn.

**Cách sử dụng:**
```
/generate-api-docs
```

### 4. `/commit` - Git Commit với Bối Cảnh

Tạo một git commit với bối cảnh động từ kho chứa của bạn.

**Cách sử dụng:**
```
/commit [optional message]
```

### 5. `/push-all` - Stage, Commit, và Push

Stage tất cả thay đổi, tạo commit, và push đến remote với các kiểm tra an toàn.

**Cách sử dụng:**
```
/push-all
```

**Kiểm tra an toàn:**
- Bí mật: `.env*`, `*.key`, `*.pem`, `credentials.json`
- API Keys: Phát hiện các khóa thực so với placeholder
- Files lớn: `>10MB` mà không có Git LFS
- Build artifacts: `node_modules/`, `dist/`, `__pycache__/`

### 6. `/doc-refactor` - Cấu Trúc Lại Tài Liệu

Cấu trúc lại tài liệu dự án để rõ ràng và dễ truy cập.

**Cách sử dụng:**
```
/doc-refactor
```

### 7. `/setup-ci-cd` - Thiết Lập Pipeline CI/CD

Triển khai pre-commit hooks và GitHub Actions để đảm bảo chất lượng.

**Cách sử dụng:**
```
/setup-ci-cd
```

### 8. `/unit-test-expand` - Mở Rộng Phủ Vùng Test

Tăng vùng phủ test bằng cách nhắm vào các nhánh chưa được test và các trường hợp ngoại lệ.

**Cách sử dụng:**
```
/unit-test-expand
```

## Cài Đặt

### Dưới dạng Skills (Khuyến Nghị)

Sao chép vào thư mục skills của bạn:

```bash
# Tạo thư mục skills
mkdir -p .claude/skills

# Với mỗi file lệnh, tạo một thư mục skill
for cmd in optimize pr commit; do
  mkdir -p .claude/skills/$cmd
  cp 01-slash-commands/$cmd.md .claude/skills/$cmd/SKILL.md
done
```

### Dưới dạng Lệnh Legacy

Sao chép vào thư mục lệnh của bạn:

```bash
# Phạm vi dự án (đội)
mkdir -p .claude/commands
cp 01-slash-commands/*.md .claude/commands/

# Sử dụng cá nhân
mkdir -p ~/.claude/commands
cp 01-slash-commands/*.md ~/.claude/commands/
```

## Tạo Lệnh Riêng Của Bạn

### Mẫu Skill (Khuyến Nghị)

Tạo `.claude/skills/my-command/SKILL.md`:

```yaml
---
name: my-command
description: Lệnh này làm gì. Sử dụng khi [điều kiện kích hoạt].
argument-hint: [đối số-tùy-chọn]
allowed-tools: Bash(npm *), Read, Grep
---

# Command Title

## Context

- Current branch: !`git branch --show-current`
- Related files: @package.json

## Instructions

1. Bước đầu tiên
2. Bước thứ hai với đối số: $ARGUMENTS
3. Bước thứ ba

## Output Format

- Cách định dạng phản hồi
- Những gì cần bao gồm
```

### Lệnh Chỉ Người Dùng (Không Tự Động Gọi)

Đối với các lệnh có tác dụng phụ mà Claude không nên kích hoạt tự động:

```yaml
---
name: deploy
description: Deploy to production
disable-model-invocation: true
allowed-tools: Bash(npm *), Bash(git *)
---

Deploy the application to production:

1. Run tests
2. Build application
3. Push to deployment target
4. Verify deployment
```

## Thực Hành Tốt Nhất

| Nên | Không Nên |
|------|---------|
| Sử dụng tên rõ ràng, hướng hành động | Tạo lệnh cho tác vụ một lần |
| Bao gồm `description` với điều kiện kích hoạt | Xây dựng logic phức tạp trong lệnh |
| Giữ lệnh tập trung vào một tác vụ | Hardcode thông tin nhạy cảm |
| Sử dụng `disable-model-invocation` cho tác dụng phụ | Bỏ qua trường description |
| Sử dụng tiền tố `!` cho bối cảnh động | Giả sử Claude biết trạng thái hiện tại |
| Sắp xếp các files liên quan trong thư mục skill | Đặt mọi thứ trong một file |

## Xử Lý Sự Cố

### Không Tìm Thấy Lệnh

**Giải pháp:**
- Kiểm tra file có trong `.claude/skills/<name>/SKILL.md` hoặc `.claude/commands/<name>.md`
- Xác minh trường `name` trong frontmatter khớp với tên lệnh mong đợi
- Khởi động lại phiên Claude Code
- Chạy `/help` để xem các lệnh có sẵn

### Lệnh Không Thực Thi Như Mong Đợi

**Giải pháp:**
- Thêm hướng dẫn cụ thể hơn
- Bao gồm các ví dụ trong file skill
- Kiểm tra `allowed-tools` nếu sử dụng các lệnh bash
- Thử với các đầu vào đơn giản trước

### Xung Đột Skill vs Lệnh

Nếu cả hai tồn tại với cùng tên, **skill sẽ được ưu tiên**. Xóa một hoặc đổi tên nó.

## Hướng Dẫn Liên Quan

- **[Skills](../03-skills/)** - Tài liệu tham khảo đầy đủ cho skills (khả năng tự động gọi)
- **[Bộ Nhớ](../02-memory/)** - Bối cảnh liên tục với CLAUDE.md
- **[Tác Nhân Con](../04-subagents/)** - Các tác nhân AI được ủy quyền
- **[Plugins](../07-plugins/)** - Bộ sưu tập lệnh được gói
- **[Hooks](../06-hooks/)** - Tự động hóa dựa trên sự kiện

## Tài Nguyên Thêm

- [Tài Liệu Chế Độ Tương Tác Chính Thức](https://code.claude.com/docs/en/interactive-mode) - Tham khảo lệnh tích hợp sẵn
- [Tài Liệu Skills Chính Thức](https://code.claude.com/docs/en/skills) - Tham khảo skills hoàn chỉnh
- [Tham Khảo CLI](https://code.claude.com/docs/en/cli-reference) - Tùy chọn dòng lệnh

---

**Cập Nhật Lần Cuối**: Ngày 1 tháng 11 năm 2026
**Phiên Bản Claude Code**: 2.1.316
**Nguồn**:
- https://code.claude.com/docs/en/commands
- https://code.claude.com/docs/en/output-styles
- https://github.com/anthropics/claude-code/releases/tag/v2.1.281
- https://code.claude.com/docs/en/hooks#hooks-in-skills-and-agents
- https://code.claude.com/docs/en/permissions#mcp
- https://code.claude.com/docs/en/changelog#2-1-299
- https://code.claude.com/docs/en/hooks#hook-lifecycle
- https://code.claude.com/docs/en/skills
- https://code.claude.com/docs/en/feature-availability#ultra-plan
- https://code.claude.com/docs/en/changelog#2-1-336
- https://code.claude.com/docs/en/changelog#2-1-337
- https://code.claude.com/docs/en/changelog#2-1-339
- https://code.claude.com/docs/en/model-config#model-aliases
- https://code.claude.com/docs/en/plugins/install#install-from-a-git-address
- https://code.claude.com/docs/en/eval-builder
- https://code.claude.com/docs/en/changelog#2-1-345
- https://code.claude.com/docs/en/commands#all-commands
- https://code.claude.com/docs/en/changelog#2-1-349
- https://code.claude.com/docs/en/advisor
- https://code.claude.com/docs/en/env-vars#variables
- https://code.claude.com/docs/en/changelog#2-1-347
- https://code.claude.com/docs/en/desktop#coming-from-the-cli
- https://code.claude.com/docs/en/remote-control#start-a-remote-control-session
- https://code.claude.com/docs/en/changelog#2-1-354
- https://code.claude.com/docs/en/model-config#change-the-effort-level-with-keyboard-shortcuts
**Các Mô Hình Tương Thích**: Claude Fable 5.2, Claude Fable 5.1, Claude Fable 5, Claude Opus 5.5, Claude Opus 5, Claude Sonnet 5.5, Claude Sonnet 5, Claude Sonnet 4.6, Claude Opus 4.8, Claude Haiku 5.5, Claude Haiku 4.5

*Phần của series hướng dẫn [Claude How To](../)*
