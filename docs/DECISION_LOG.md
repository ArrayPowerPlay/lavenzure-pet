# DECISION_LOG — Lavenzure Desktop Pet

> Nhật ký các quyết định đã chốt giữa user và AI agent, mới nhất ở dưới cùng. Mỗi mục ghi: quyết định, lý do (nếu có), và trạng thái (đã làm / chờ làm / còn bàn).
> Các quyết định kỹ thuật tổng thể từ trước ngày 2026-11-12 (bảng quyết định + lịch sử thay đổi) từng nằm trong `docs/CONTEXT.md`; file đó đã bị xóa ngày 2026-11-14 (lượt 33), bản cuối còn trong git: `git show 589459d:docs/CONTEXT.md`. Phần còn đúng đã gộp vào mục "Locked decisions" của `CLAUDE.md`. File này bắt đầu ghi từ 2026-11-12.
> Kế hoạch theo giai đoạn (A-F) nằm ở cuối [implementation_plan.md](./implementation_plan.md), mục "Kế hoạch tiếp theo".

## 2026-11-12

### Model Gemini cho chat
- **Quyết định:** dùng `gemini-flash-latest` (gọi qua endpoint `v1beta`, khai báo `llm.api_version` trong `config.yaml`).
- **Lý do:** Google đã ngừng `gemini-2.0-flash` (API trả lỗi 404), làm chat hỏng hoàn toàn. `gemini-flash-latest` là tên luôn trỏ tới bản Flash mới nhất, nên không bị hỏng lại khi Google ngừng một bản cụ thể.
- **Trạng thái:** đã làm.

### README hai ngôn ngữ
- **Quyết định:** `README.md` là bản tiếng Anh, `README_vi.md` là bản tiếng Việt, hai bản luôn cập nhật cùng nhau.
- **Trạng thái:** đã làm.

### Vị trí tài liệu
- **Quyết định:** mọi file `.md` ngoài README đều nằm trong `docs/`.
- **Trạng thái:** đã chuyển `CONTEXT.md`, `implementation_plan.md`, `ANIMATION_TUTORIAL.md` và file này vào `docs/`. Riêng `CLAUDE.md` vẫn ở thư mục gốc (đã chốt, xem mục `CLAUDE.md` bên dưới).

### Kế hoạch giai đoạn A, B, D, F
- **A — cho app dùng được hằng ngày:** đồng ý. Đã làm A1-A6 (đổi model, báo lỗi dễ hiểu, log ra file, không crash khi thiếu key, công cụ chịu lỗi mạng, chỉ chạy 1 bản). Còn A7: user thử trên desktop thật.
- **B — chat và bong bóng thoại:** đồng ý. Đã làm B1-B5.
- **D — chất lượng code:** đồng ý. Đã làm D1-D4 (pytest, ruff, docstring, dọn tài liệu).
- **F — đóng gói `.exe`:** để sau.

### Giai đoạn C — khay hệ thống
- **C1. Icon khay hệ thống vẽ đúng hình nhân vật:** đồng ý, **đã làm** (chờ user duyệt).
- **C2. Menu của icon khay hệ thống:** thay bằng quyết định mới bên dưới (mục "Menu khay hệ thống + cửa sổ Settings").
- **C3. Bật tự khởi động cùng Windows:** để sau.

### Giai đoạn E — nhân vật sống động hơn
- **E1. Biểu cảm theo nội dung chat:** đồng ý, **đã làm** (chờ user duyệt). AI gửi kèm một cảm xúc cho mỗi câu trả lời; có thêm lựa chọn **`other`** cho trường hợp AI không xác định được cảm xúc phù hợp — khi đó pet **không kích hoạt biểu cảm nào** (giữ nguyên nét mặt đang có, chỉ có miệng nói như bình thường).
- **E2. Hành vi theo ngữ cảnh:** đồng ý phần "ngủ gật khi máy không được dùng lâu" và "ban đêm lửa dịu hơn", **đã làm** (chờ user duyệt). Phần "gọi thì pet chạy lại gần con trỏ chuột": **tạm bỏ** (user chốt sau, xem bên dưới).
- **E3. Animation nâng cao theo ảnh mẫu (tay, củi, chảo trứng…):** chưa quyết.

### Cách làm việc trong phiên này
- Phiên 2026-11-12 (sau khi xong A, B, D) **chỉ bàn và ghi quyết định**, chưa code C1 / E1 / E2.

### Menu khay hệ thống + cửa sổ Settings (thay cho C2)
- **Quyết định:** menu chuột phải của icon khay hệ thống chỉ còn **2 mục: `Hide Pet`/`Show Pet` và `Settings`**.
- Bấm `Settings` mở **một cửa sổ nhỏ, đơn giản** để chỉnh cấu hình. **Chỉnh những cấu hình nào: user chưa chốt.**
- **Trạng thái:** **đã làm** theo bản 3 mục ở lượt 5 (`Hide/Show Pet`, `Settings` trống, `Quit App`); chờ user duyệt.

### Tương tác chuột với pet
- **Chuột trái vào pet:** pet chơi **một hoạt ảnh ngẫu nhiên** (chọn từ một bộ hoạt ảnh).
- **Chuột phải vào pet:** hiện menu nhỏ có 2 lựa chọn:
  - **`Chat`** — mở **bong bóng chat** cạnh pet để chat. Sau khoảng **30 giây không chat**, bong bóng chat **tự đóng**.
  - **`Idle`** — pet **nằm yên** một chỗ (thôi đi lại / bay / nhảy).
- **Trạng thái:** **đã làm** (chờ user duyệt). Thay cho cách cũ (chuột trái = mặt vui + câu thoại ngẫu nhiên; chuột phải = mở thẳng cửa sổ chat).

### Hẹn giờ (`set_timer_reminder`)
- **Quyết định:** chưa phát triển thêm; user sẽ cân nhắc sau.

### "Gọi pet" (một phần của E2)
- **Quyết định:** tạm bỏ.

### `CLAUDE.md`
- **Quyết định:** giữ ở thư mục gốc (ngoại lệ duy nhất của quy tắc "mọi `.md` ngoài README nằm trong `docs/`"), vì Claude Code chỉ tự đọc file này ở thư mục gốc hoặc `.claude/`.

### Chốt thêm (2026-11-12, lượt 3)
- **Menu khay hệ thống:** sửa lại thành **3 mục: `Hide Pet`/`Show Pet`, `Settings`, `Quit App`** (thay cho quyết định 2 mục ở trên).
- **Hẹn giờ (`set_timer_reminder`):** **tạm tắt** — gỡ khỏi danh sách công cụ của AI cho tới khi user quyết phát triển lại (giữ code để bật lại sau).
- **Chuột trái — bộ phản ứng ngẫu nhiên:** mỗi lần click, pet chọn ngẫu nhiên **một** phản ứng trong bộ; "nói một câu ngẫu nhiên" (từ `data/click_reactions.json`) là **một phản ứng trong bộ**, không đi kèm mọi lần. Bộ gồm **tất cả hoạt ảnh của pet đã có và sẽ có** → khi làm, mỗi hoạt ảnh mới phải tự đăng ký vào bộ này.
- **Idle:** khi pet đang Idle, mục trong menu chuột phải đổi thành **`Wander`** để cho pet đi lại tiếp. Idle có **tư thế nằm nghỉ / ngủ riêng** (hoạt ảnh mới cần vẽ).
- **Bong bóng chat — đếm 30 giây:** **không đếm** khi user đang gõ hoặc khi AI đang trả lời.
- **Bong bóng chat — lịch sử:** cuộn lên để đọc lại tin cũ, chat bao nhiêu cũng được. Không chat trong **15 phút** thì xóa toàn bộ lịch sử (cả phần AI nhớ), không có cách nào lấy lại. Bong bóng tự đóng sau 30 giây **không** xóa lịch sử — mở lại trong vòng 15 phút vẫn thấy tin cũ. (User đề xuất, Claude đồng ý; thay mốc 10 phút cũ trong CONTEXT.md, code vẫn đang 10 phút cho tới khi làm.)
- **Pet hiện ở đâu:** giữ quyết định cũ (2026-08-13) — pet **luôn nổi trên mọi ứng dụng/web**, không chỉ ở desktop.

### Chốt thêm (2026-11-12, lượt 4)
- **Chat:** dùng **bong bóng chat** (khung bo tròn có đuôi chỉ vào pet, dính theo pet, cỡ gọn, cuộn được, tự đóng) **thay hẳn cửa sổ chat** hiện tại.
- **Bộ phản ứng ngẫu nhiên (chuột trái):** **không** gồm mặt cảnh báo (`alert`) và tư thế ngủ (dành cho Idle).
- **Nội dung cửa sổ Settings:** chốt sau.

### Chốt thêm (2026-11-12, lượt 5)
- **Chuột trái khi đang cảnh báo:** chỉ tắt cảnh báo như hiện tại, **không** chơi phản ứng ngẫu nhiên.
- **Câu nói tự động sau 15 phút rảnh (fact/joke):** **giữ**, nhưng **không nói khi pet đang ngủ** (Idle hoặc ngủ gật).
- **Câu trả lời ngắn hiện trên bong bóng thoại (B4):** **bỏ**, vì chat đã là bong bóng gắn với pet.
- **Trong lúc chat:** pet **đứng yên** khi bong bóng chat đang mở; đóng chat thì đi lại tiếp.
- **Idle gặp sự kiện:** chọn `Chat`, kéo pet, hoặc có cảnh báo khi pet đang ngủ thì pet **tỉnh dậy**; xong việc thì **quay lại ngủ**.
- **Ngôn ngữ trả lời trong chat:** AI **đáp theo ngôn ngữ user gõ** (gõ tiếng Việt thì đáp tiếng Việt). Các câu pet tự nói (click, fact/joke, cảnh báo) vẫn **tiếng Anh**.
- **Ứng dụng toàn màn hình:** **không** tự ẩn pet. Muốn tắt thì bấm `Hide Pet` trong menu khay hệ thống.

- **E2 — ngủ gật:** pet tự ngủ gật sau **10 phút** không đụng chuột/bàn phím, tự tỉnh khi user dùng máy lại. Khác Idle (Idle do user bảo, nằm tới khi bấm `Wander`).
- **E2 — ban đêm:** từ **20h tối đến 5h sáng** (user chọn, thay đề xuất 22h–6h). Ban đêm chỉ đổi dáng vẻ (lửa dịu, màu trầm, cử động chậm), **không** tự làm pet ngủ. Hai mốc này sau có thể cho chỉnh trong Settings.

### Chốt thêm (2026-11-12, lượt 6) — E1 biểu cảm
Ảnh tham khảo đã chuyển vào `docs/references/`: `calcipher.jpg` (ảnh gốc) và `calcipher_picked.jpg` (user đánh số 7 hình, gạch xanh). Danh sách này thay đề xuất 8 cảm xúc trước của Claude.
- **Vui (`happy`):** thay mặt vui hiện tại bằng **hình 1 và 2**, mỗi lần chọn ngẫu nhiên một mặt. 1 = mắt lim dim liếc ngang, cười mở; 2 = mắt nhìn lên, cười mở.
- **Hoảng hốt (`scared`):** **hình 3** — lửa bùng to, mắt tròn, miệng há rộng.
- **Tức giận (`angry`):** **hình 6**, thêm **lông mày chau xuống**, mắt hơi nheo để không lẫn với hình 3. Tạm thời lửa bùng ra hai bên thay cho tay; **sau này phải làm tay** (ghi ở E3).
- **Chill (`chill`):** **hình 7**, **vẽ cả cái chảo**. Ưu tiên thấp: làm sau các biểu cảm khác.
- **Tư thế bay (FLOAT):** **hình 4** khi bay bình thường, **hình 5** lúc vừa cất cánh ("triệu hồi" khúc củi để bay). Khúc củi được làm sớm, riêng cho lúc bay.
- **Giữ** `surprised`, `thinking` có sẵn. **Bỏ** `sad` và các cảm xúc Claude đề xuất trước đó.
- **Danh sách AI chọn:** `happy`, `scared`, `angry`, `chill`, `surprised`, `thinking`, `other`.
- **Dáng người không cố định:** Lavenzure là ngọn lửa biến dạng tùy ý, nên mỗi biểu cảm được tự do đổi hình dáng cơ thể (phình to, bè thành gần hình chữ nhật, kéo dài theo chiều dọc…) sao cho hợp nhất với cảm xúc, không bó buộc vào một khuôn dáng chung.

## Chốt sau (user chủ động để lại)

- Nội dung cửa sổ Settings.
- Hoạt ảnh nâng cao (E3): tay (cần cho mặt `angry`), ôm/gặm củi, trứng… Tư thế ngủ của Idle (sẽ vẽ khi làm).
- C3 tự khởi động, F đóng gói `.exe`, chat bằng giọng nói, phát triển lại hẹn giờ.

### Chốt thêm (2026-11-12, lượt 7) — trước khi code
- **Thứ tự làm:** G4 (tắt hẹn giờ) → G3 (bong bóng chat) → G1 + G2 (chuột trái/phải) → E1 (vui, hoảng, giận, bay trên củi + AI chọn cảm xúc) → E2 (tư thế ngủ, ngủ gật, ban đêm) → C1 + menu khay → `chill` + chảo.
- **Tư thế ngủ (dùng chung cho Idle và ngủ gật):** mặt mắt nhắm cười trong ảnh gốc (hàng 4, giữa); lửa lùn xuống, bè ra, thở chậm, thỉnh thoảng bay chữ "z".
- **E1 — biểu cảm giữ bao lâu:** khoảng 5 giây khi câu trả lời hiện ra, rồi về mặt bình thường.
- **Khúc củi lúc bay:** hiện ra kèm tia lửa khi cất cánh, tan thành tàn lửa khi đáp xuống.
- **Cửa sổ Settings:** **tạm để trống** (mục `Settings` trong menu khay vẫn có, nội dung chốt sau).
- **Ảnh tham khảo `docs/references/`:** **không đưa lên git** (repo public, ảnh là tranh của họa sĩ khác @nyatche); thư mục nằm trong `.gitignore`, chỉ giữ ở máy.

### Kết quả lượt 8 (2026-11-12) — đã code xong lượt 7, chờ user duyệt
- Đã làm: G4, G3, G1 + G2, E1, E2, C1 + menu khay, `chill` + chảo (từng phần một commit).
- **Biểu cảm bám theo ảnh user chọn** (`calcipher_picked.jpg`, user nhắc lại trong phiên): vui hình 1 (mắt lim dim liếc ngang, cười há) và hình 2 (mắt đảo lên một bên, cười há chữ D); hoảng hình 3 (lửa bè gần vuông, viền tua tủa, mắt to tròn tách xa, miệng há rất to); giận hình 6 (hai tay lửa mềm chìa ngang rồi cong lên thành nắm đấm) + lông mày chau, mắt nheo; bay hình 4 (bám khúc củi bằng hai tay nhỏ); cất cánh hình 5 (mắt tròn, miệng há); `chill` hình 7 (lửa bẹt, chảo rộng bằng thân đè trên đầu, mắt lim dim liếc ngang, miệng lượn sóng).
- **Claude tự quyết (user có thể đổi):** đang ngủ mà click trái thì pet tỉnh, chơi một phản ứng rồi ngủ lại; phản ứng không bao giờ lặp lại hai lần liền; khi pet đang bay (trên không) thì phản ứng vẫn chơi trên khúc củi; chọn `Idle` lúc đang bay thì pet lượn xuống đất (tối đa ~3 giây) rồi mới ngủ.

### Lượt 9 (2026-11-12) — user góp ý 7 điểm, đã sửa, chờ duyệt
- **Mặt bình thường:** miệng chuyển sang "ồ" giờ **biến hình liền một nét** (không còn mờ / chồng hai miệng); chữ "o" tròn thật.
- **Vui:** miệng bo tròn như hình 1 / 2 và **luôn nằm dưới mắt, có khoảng hở** (áp dụng cho mọi biểu cảm; riêng chỗ giữa hai mắt thì vòm miệng được nhô lên cao hơn, như hình 3).
- **Hoảng:** lửa tua tủa bằng các lưỡi lửa liền khối **bốc dần lên trên** (cao nhất ở hai góc đỉnh), không còn vệt cắt dọc / mảnh lửa rời; miệng vòm cung to, có cổ họng và lưỡi.
- **Giận:** theo ảnh a2 — **bỏ lông mày rời**, mí trên cắt chéo đậm (chính nó là lông mày), con ngươi trừng lên từ góc trong, miệng nhỏ có chóp nhọn; mắt miệng cách nhau rõ.
- **Chill:** mí phẳng lim dim, con ngươi liếc ngang, miệng cười lượn sóng dài; **chảo nằm trong ngọn lửa**: mép lửa trùm lên đáy chảo, lưỡi lửa liếm lên hai bên, thành chảo đỏ rực nóng; hơi nước / mỡ bắn vẫn bay phía trước.
- **Ngủ:** các thông số mặt chuyển kiểu "tăng tốc rồi giảm tốc" (không giật ngay khung đầu); lúc thiu thiu ngủ mí mắt sụp và mặt giãn ra chậm.
- **Bay trên củi:** hai tay là **một cục tròn** (như tay Doraemon), mọc ra từ thân, phủ lên mặt trước khúc củi; bỏ vạch ngón.

### Lượt 10 (2026-11-12) — user góp ý 8 điểm + thêm hình 8, đã sửa, chờ duyệt
- **Chill (hình 7):** mắt hình hạt chanh, mí trên cong vòm, con ngươi nép dưới mí liếc ngang; miệng cười dài, hai khóe cuộn lên thành móc nhỏ (một nét liền). **Chảo đặt lên đầu, vẽ phía trước lửa**: đáy chảo nằm ngay trên mắt, chảo hơi nghiêng, cán chúc xuống một bên, lửa lộ ra hai bên và phía sau; chảo rơi xuống rồi đứng yên (không nảy đè lên mắt).
- **Chill không đi cùng khúc củi:** đang bay trên củi mà gặp `chill` thì hiện mặt vui thay; click ngẫu nhiên lúc đang bay không chọn `chill`.
- **Lửa của hoảng / chill:** lưỡi lửa hai bên chỉ mọc ở nửa trên thân và luôn uốn hướng lên; bỏ các cục nhọn chĩa ngang.
- **Trên khúc củi:** mặt nhích lên, miệng không bao giờ xuống quá một mức cố định; hai tay tròn dời ra hai bên → tay không che miệng.
- **Giận (hình 6):** miệng há rộng và cao, bo tròn; mắt nhìn thẳng phía trước, mắt đặt cao hơn để có chỗ cho miệng. Tay lửa là một đường cong mềm thuôn dần, nắm đấm tròn, lõi vàng; hết vệt cung lạ trong nắm đấm.
- **Vui:** không nhảy nữa (chỉ tia lửa + bùng lửa). Mặt 1 theo hình 1: mắt cong vòm, con ngươi nép dưới mí, bỏ nét ngang giống lông mày.
- **Ngủ:** không chớp mắt khi đang ngáp / ngủ → mắt chỉ nhắm một lần rồi ngủ luôn. Mắt nhắm là **một nét duy nhất** uốn dần từ mí nhắm sang vòng cung "^", không chồng hai hình.
- **Hình 8 — biểu cảm mới `yuck`:** hai mắt lệch nhau (một mắt nheo dưới mí chéo, mắt kia to, méo hình quả trứng, hơi nghiêng; hai con ngươi chụm vào giữa), miệng há méo lượn sóng, lưỡi thè ra ở một khóe. Mỗi lần chơi ngẫu nhiên lật trái/phải. Có trong bộ phản ứng khi click trái và nút "Yuck" trong `character_preview.py`.
- **Claude tự quyết (user có thể đổi):** `yuck` **chưa** thêm vào danh sách cảm xúc AI chọn khi chat; **chưa vẽ vỏ trứng** trong miệng (chỉ lưỡi thè).

### Lượt 11 (2026-11-12) — user góp ý 5 điểm sau lượt 10, đã sửa, chờ duyệt
- **Vui (hình 1):** mắt thành **một hình hạt hạnh nhân** liền nét (mép trên cong thấp, đáy tròn, hai khóe nhọn), con ngươi treo dưới mép trên; miệng là hình bầu dục bo tròn, bỏ chỗ lõm giữa môi trên.
- **Khoảng cách mắt – miệng:** miệng luôn cách mắt xa hơn trước (áp dụng cho mọi biểu cảm, gồm vui và ngáp / ngủ).
- **Chill (hình 7):** cùng kiểu mắt hạnh nhân; miệng là **một đường cong nhẹ liền nét**, hai đầu cuộn lên thành móc nhỏ (bỏ kiểu đáy phẳng gãy góc).
- **Ngồi trên khúc gỗ:** hai tay giờ **là một phần của ngọn lửa** (vẽ trong shader): đáy thân đặt phẳng lên khúc gỗ (khúc gỗ vẽ phía sau lửa), tay mọc ra từ thân với cùng viền đỏ, dải cam, lõi vàng → liền một khối, không còn viền chèn lên dải màu. Bộ vẽ dự phòng (`metaball` / `baked`) vẫn dùng tay vẽ riêng như cũ.
- **Giận:** **bỏ hẳn tay** (xóa cả phần code tay trong shader).

### Lượt 12 (2026-11-12) — user góp ý 4 điểm + 1 nhắc thêm, đã sửa, chờ duyệt
- **`yuck` vào danh sách cảm xúc AI chọn** (user trả lời câu hỏi lượt 10/11): AI giờ chọn được `[yuck]` (ghê / kinh / dở tệ). **Không vẽ vỏ trứng** trong miệng.
- **Ngủ không nhìn theo chuột:** lúc ngáp / ngủ (cả Idle lẫn ngủ gật) mặt và mắt không dõi theo con trỏ nữa, từ từ quay về nhìn thẳng.
- **Vui hình 1 và chill hình 7 — chép y hệt ảnh mẫu, không tự chế:** mắt và miệng của hai biểu cảm này được **dò lại (trace) từ chính ảnh `calcipher_picked.jpg`** rồi lưu thành dữ liệu (`src/overlay/face_refs.py`), không còn ước lượng bằng tham số. Mặt chuyển dần (morph) từ mặt thường sang mặt chép, vẫn chớp mắt được. Vui hình 1: mắt nửa vòm đáy phẳng, con ngươi dài treo dưới mép trên liếc phải; miệng mở có **chỗ lõm nhẹ giữa môi trên** đúng như hình (thay quyết định "bỏ chỗ lõm" ở lượt 11), lưỡi hồng nửa dưới. Chill hình 7: mặt nghiêng (bên phải cao hơn), mắt nửa vòm con ngươi to liếc phải, miệng một nét lượn sóng dài, mỗi khóe có một nét ngắn cắt ngang (lúm má).
- **Claude tự quyết (user có thể đổi):** hai mặt chép **không lật trái/phải** ngẫu nhiên nữa (để giống y ảnh); mặt vui hình 2 giữ nguyên (vẫn chọn ngẫu nhiên hình 1 / hình 2); khi đang nói, miệng chép của vui khép mở theo lời, miệng chill (đang khép) thì tạm mở ra như miệng nói thường.
- **Tay trên khúc gỗ theo hình 4:** thân ngồi đè lên khúc gỗ (nửa dưới bè rộng ra như có sức nặng), mép dưới thân phủ nhẹ xuống mặt trước khúc gỗ, hai tay là hai thùy tròn của chính thân đó buông xuống. Phần đè lên gỗ **toàn màu vàng tới tận viền** (hết dải cam / đỏ quanh tay và vệt cam ngang đáy), dải đỏ / cam hai bên thân chạy xuống tới khúc gỗ như hình 4.

### Lượt 13 (2026-11-12) — user duyệt hoạt ảnh lượt 12; làm README, A7 và hiệu năng
- **User duyệt hoạt ảnh** ("khá đẹp và ưng ý") → chuyển sang A7 (thử trên desktop thật) và Phase 12 (hiệu năng).
- **README** (cả hai bản): đầu trang là ảnh pet cắt từ khung hình thật của bộ vẽ shader (`docs/images/hero.png`), thêm dải biểu cảm (`docs/images/expressions.png`) và mục giới thiệu hoạt ảnh. Ảnh do code của repo tự vẽ, không dùng ảnh tham khảo của họa sĩ khác.
- **A7:** checklist ở `docs/TEST_CHECKLIST.md`; phần tự kiểm bằng `src/desktop_check.py` đã PASS.
- **Hiệu năng — Claude tự quyết (không đổi hình ảnh):** numpy chỉ dùng 1 luồng OpenBLAS (trước đó giữ sẵn ~490 MB RAM); đọc ảnh lửa từ GPU qua 2 bộ đệm PBO, ảnh lửa trễ 1 khung (~16 ms, mắt không thấy), hình giống hệt từng pixel.
- **Chat chậm (user hỏi, 2026-11-13):** API và mạng ổn (ping ~0,09 giây, không lỗi, không gọi lại). Nguyên nhân: `gemini-flash-latest` giờ là gemini-3.8-flash, bản Flash đầy đủ luôn "suy nghĩ" (~180-260 token) → 2,7-5,4 giây mỗi lần gọi, câu cần công cụ gọi 2 lần → 4-8 giây. **User chọn:** đổi sang **`gemini-flash-lite-latest`** (1,4-3,7 giây/câu) và **làm streaming luôn** (chữ hiện dần, mặt cảm xúc hiện ngay khi thẻ cảm xúc tới).
- **Claude tự quyết (user có thể đổi):** nếu model viết vài chữ rồi mới gọi công cụ, phần chữ đó bị thay bằng câu trả lời sau; nếu lỗi giữa chừng, phần chữ đã hiện vẫn giữ và câu báo lỗi hiện bên dưới; miệng pet nhép liên tục khi chữ đang tới.
- **Sửa lỗi có sẵn (phát hiện khi thử streaming):** câu trả lời của AI trước giờ được xử lý ở luồng phụ của agent chứ không phải luồng giao diện (vì `LavenzureApp` không phải `QObject`, PySide gọi thẳng hàm trong luồng phụ) → có thể làm app crash ngẫu nhiên khi chat. Giờ `LavenzureApp` là `QObject`, các hàm nhận câu trả lời là `@Slot` nối kiểu queued → luôn chạy ở luồng giao diện (đã thử 3 câu hỏi trên app thật).
- **Mục tiêu hiệu năng đề xuất** (user có thể đổi): CPU dưới 2% cả máy, GPU dưới 10%, RAM dưới 250 MB, không tăng dần theo giờ, ~60 fps.

### Lượt 14 (2026-11-13) — giảm CPU / GPU
- **Đo 60 phút sau tối ưu lượt 13:** CPU 3-4% cả máy, GPU 12-13%, RAM ~220 MB không tăng → vẫn trên mục tiêu CPU/GPU. Claude đưa 5 cách, **user chọn:**
  1. **Làm luôn** cách 1 (bớt tính toán thừa, không đổi hình ảnh).
  2. Cách 2 (tốc độ khung hình tự đổi) và cách 4 (lửa độ phân giải thấp) **thành chế độ bật/tắt** để user tự thử từng tổ hợp rồi duyệt.
  3. Cách 3 (tạm dừng khi có app toàn màn hình) và cách 5 (lửa 30 khung/giây, chuyển động 60) **chưa làm**.
- **Cách 1 (đã làm):** giá trị biểu cảm đã tới đích thì dừng tính; hình học mắt (bị hỏi 6 lần mỗi khung) tính 1 lần; môi, vùng an toàn, viền mắt chép tính bằng numpy; ngữ cảnh OpenGL giữ nguyên giữa các khung; mép trên ngọn lửa (chỗ sinh tàn lửa) chỉ đọc 1/3 số cột. Ảnh vẽ từng khung so với trước giống hệt (chỉ lệch dưới 1 pixel / vị trí tàn lửa ngẫu nhiên). Đo thử: ~8,5 → ~7,2 ms/khung.
- **Claude tự quyết (user có thể đổi):** hai chế độ nằm trong **cửa sổ Settings** (khay → `Settings`), bật/tắt có hiệu lực ngay, kèm dòng hiển thị số khung/giây đang vẽ và lý do (đang di chuyển / đứng yên / ngủ). Lựa chọn được nhớ trong `%LOCALAPPDATA%\Lavenzure\settings.json`; mặc định (cả hai tắt) nằm ở `config.yaml` mục `performance`. "Tốc độ tự đổi": 60 fps khi đi / bay / nhảy / bị kéo / đang phản ứng (click, cảm xúc AI) / đang nói; 30 fps khi đứng yên; 15 fps khi ngủ (số chỉnh trong `config.yaml`). "Lửa nhẹ": độ phân giải lửa 1,5 thay vì 2,0 (~56% số điểm ảnh).
- **Đo nhanh trên app thật** (mỗi tổ hợp 60 giây, pet chủ yếu đứng yên; máy 16 luồng): tắt cả hai 3,2% CPU / GPU 12%; tốc độ tự đổi 2,0%; lửa nhẹ 2,9%; cả hai 1,7%.

### Lượt 15 (2026-11-13) — user chốt lửa nhẹ, thử 45 / 30 fps
- **User chốt "lửa nhẹ"** → `performance.lite_flame: true` (luôn bật; theo yêu cầu user, ô bật/tắt "Lite flame" đã **bỏ khỏi Settings** vì đã là mặc định — muốn tắt thì sửa `config.yaml`).
- **User muốn thử 30 fps và 45 fps cho mọi hoạt ảnh** → Settings có thêm mục **Frame rate: 60 / 45 / 30 fps** (giới hạn số khung/giây cho mọi hoạt ảnh, bật ngay, được nhớ; mặc định = `character.fps` 60).
- **Claude tự quyết (user có thể đổi):** chế độ "tốc độ tự đổi" vẫn giữ để thử kèm, mức đứng yên / ngủ không bao giờ vượt giới hạn đã chọn. Màn hình 60 Hz chỉ hiện được khung ở mỗi lần làm mới (16,7 ms), nên 45 fps = vẽ 3 lần trong mỗi 4 lần làm mới → nhịp không đều tuyệt đối (16,7 / 16,7 / 33,3 ms), có thể thấy hơi lắc nhẹ khi pet di chuyển; 30 fps thì đều.

### Lượt 16 (2026-11-13) — user chốt 30 fps
- **User chốt 30 fps mặc định** cho mọi hoạt ảnh (`character.fps: 30`); Settings vẫn cho chọn **45 / 60**. Settings giờ chỉ còn mục Frame rate (thứ tự 30 / 45 / 60).
- **Bỏ chế độ "tốc độ khung hình tự đổi"** (ô Adaptive trong Settings và toàn bộ code của nó: mức đứng yên / ngủ, `calm_fps`, `sleep_fps`).
- **User hỏi 45 fps có phổ biến không:** không. Các mức hay dùng: 24 (phim), 25 / 50 (TV châu Âu), 30 / 60 (video, game, màn hình 60 Hz), 120 / 144 (màn hình tần số cao). Màn hình 60 Hz chỉ hiện đều các mức chia hết 60 (60, 30, 20, 15); 45 phải vẽ 3 lần bỏ 1 lần nên nhịp không đều. **Claude tự quyết (user có thể đổi):** vẫn giữ nút 45 vì user muốn có; nếu muốn thay bằng mức khác thì báo.

### Lượt 17 (2026-11-13) — bỏ mức 45 fps
- **User yêu cầu bỏ mốc 45 fps** trong code và Settings; chỉ giữ **30 và 60**. Settings Frame rate giờ có 2 nút: 30 (mặc định) / 60.
- **Claude tự quyết (user có thể đổi):** nếu file settings cũ lưu 45 thì app tự chuyển về mức gần nhất còn lại (30 hoặc 60) khi mở. `FramePacer` giữ nguyên (vẫn giúp nhịp đều khi timer lệch nhẹ), chỉ bỏ phần mô tả riêng cho 45 fps.

### Lượt 18 (2026-11-14) — cảnh báo bớt phiền, Hide Pet ở chuột phải, khung tin nhắn
- **Lý do:** RAM máy user thường ở ~93% (Chrome, WSL, WebView2, phần mềm Dell, VNPT Threat Protection…; pet chỉ ~0,3 GB). Click tắt cảnh báo thì 45 giây sau pet báo lại, nên báo liên tục.
- **User chốt:** click tắt cảnh báo → pet **im 10 phút** rồi mới báo lại nếu vẫn quá ngưỡng (`system_status.snooze_minutes: 10`, áp cho cả CPU / RAM / pin).
- **User chốt:** đang cảnh báo mà chọn `Idle` → tắt cảnh báo (cũng im 10 phút) và pet đi ngủ luôn.
- **User chốt:** thêm **`Hide Pet`** vào menu chuột phải của pet (không cần vào icon khay); hiện lại bằng icon khay → `Show Pet`.
- **User chốt:** trong bong bóng chat, **mỗi tin nhắn có khung bo tròn riêng**. **Claude tự quyết (user có thể đổi):** tin của user bên phải, nền cam nhạt viền cam; tin của pet bên trái, nền trắng viền đỏ nâu; khung ôm vừa chữ.
- **Claude tự quyết (user có thể đổi):** hết 10 phút mà pet đang ngủ (Idle) và máy vẫn quá ngưỡng thì cảnh báo vẫn đánh thức pet như trước.

### Lượt 19 (2026-11-14) — chọn cải tiến, lập TASKS.md
- Claude đề xuất 8 cải tiến; **user chỉ thấy 2 mục đáng làm:** nhắc việc + Pomodoro, kéo file thả vào pet. Cả hai **pending**: chỉ làm khi user chốt.
- Lập **`docs/TASKS.md`** (danh sách việc cần làm: pending / nghiên cứu / không chọn).
- User hỏi về tương tác với icon desktop và thành phần trong app / web → Claude thử thật (chỉ đọc) và ghi 7 hướng (N1-N7) kèm độ khả thi vào `TASKS.md`; chờ user chọn.

### Lượt 20 (2026-11-14) — câu quan tâm mỗi 5 phút, Pomodoro, biểu cảm cool (CHƯA CODE)

> User yêu cầu ghi lại, **chưa code**. Các chi tiết ghi "Claude đề xuất" là gợi ý, chờ user chốt.

#### 1. Câu quan tâm mỗi 5 phút
- **User chốt ý tưởng:** cứ **5 phút** pet nói 1 câu quan tâm tới user (nhắc ngủ sớm, hỏi ăn sáng chưa, hỏi ngày hôm nay thế nào, mong sự xuất hiện của pet sưởi ấm trái tim user…). Có **khoảng 20 câu tiếng Anh + 20 câu tiếng Việt**; ngôn ngữ theo mục **Language** trong Settings.
- **Hiện trạng:** Settings hiện **chưa có mục Language** (chỉ có Frame rate) → phải thêm mục này: `English` / `Tiếng Việt`. Quy tắc "mọi câu pet nói trên màn hình là tiếng Anh" trong `CLAUDE.md` sẽ phải sửa khi làm.
- **Claude đề xuất cách chạy:**
  - Câu nằm trong file dữ liệu `data/care_lines.json` (mỗi ngôn ngữ một danh sách), sửa câu không cần đụng code. Chu kỳ chỉnh trong `config.yaml` (`care_lines.interval_minutes: 5`).
  - Một số câu **chỉ hợp vài giờ trong ngày** (hỏi ăn sáng chỉ buổi sáng, nhắc ngủ chỉ buổi tối / khuya) → mỗi câu có khung giờ, tới lượt thì chỉ bốc trong các câu hợp giờ.
  - Bốc kiểu "xáo bài": nói hết các câu hợp giờ rồi mới lặp lại, không bao giờ nói 2 lần liền một câu. Lưu ý: 5 phút/câu = 12 câu/giờ, nên với 20 câu thì **khoảng 1,5 giờ là bắt đầu lặp** — muốn ít lặp thì thêm câu hoặc giãn chu kỳ.
  - **Không nói khi:** pet đang ngủ / user đi vắng (không có ai đọc), đang có cảnh báo, đang mở bong bóng chat, đang trong giờ tập trung Pomodoro. Bị bỏ qua thì đếm lại 5 phút từ lúc rảnh.
  - Bong bóng tự tắt sau ~8 giây; pet làm mặt `happy` hoặc `chill` khi nói.
- **Cần chốt trước khi làm:**
  - Language chỉ đổi câu quan tâm, hay đổi **mọi câu pet nói** (phản ứng khi click, fact/joke, cảnh báo, nhắc việc)? Claude đề xuất: đổi tất cả cho thống nhất (khi đó phải dịch thêm các file câu có sẵn). Chat với AI vẫn trả lời theo ngôn ngữ user gõ như hiện nay.
  - Giữ hay bỏ **fact/joke khi rảnh 15 phút** đang có (dễ chồng lên câu quan tâm)? Claude đề xuất: gộp chung một nhịp — mỗi 5 phút bốc câu quan tâm là chính, thỉnh thoảng (vd 1/4) thay bằng fact/joke.
  - Có cho tắt / chỉnh chu kỳ trong Settings không, hay chỉ trong `config.yaml`?
- **Danh sách câu (Claude soạn, user sửa thoải mái).** Khung giờ: *sáng* 5-10h, *trưa* 11-13h, *tối* 17-20h, *đêm* 22-4h, *chiều tối* 18-23h; không ghi = lúc nào cũng được.

| # | English | Tiếng Việt | Khung giờ |
|---|---|---|---|
| 1 | Good morning! Let's make today a good one. | Chào buổi sáng! Hôm nay cùng cố lên nhé. | sáng |
| 2 | Have you had breakfast yet? Don't skip it! | Bạn ăn sáng chưa đó? Đừng bỏ bữa nha! | sáng |
| 3 | Lunch time soon. Eat something warm, okay? | Sắp trưa rồi, nhớ ăn gì đó cho ấm bụng nhé. | trưa |
| 4 | Dinner time! Did you eat yet? | Tới giờ ăn tối rồi, bạn ăn chưa? | tối |
| 5 | It's getting late. Try to sleep early tonight, okay? | Khuya rồi đó, tối nay ngủ sớm chút nha. | đêm |
| 6 | Still up? Your bed misses you. Go get some sleep! | Vẫn còn thức à? Đi ngủ thôi, mai còn có sức nè. | đêm |
| 7 | Rough day? Be kind to yourself tonight. | Hôm nay mệt hả? Tối nay nhớ thương bản thân một chút nha. | chiều tối |
| 8 | How's your day going so far? | Hôm nay của bạn thế nào rồi? | |
| 9 | Take a sip of water. I'll wait! | Uống một ngụm nước đi, mình đợi nè! | |
| 10 | Give your eyes a break. Look at something far away for 20 seconds. | Cho mắt nghỉ chút đi: nhìn ra xa 20 giây nhé. | |
| 11 | Stretch your shoulders a little. Ahh, better? | Vươn vai một cái nào. Dễ chịu hơn chưa? | |
| 12 | Sit up straight! Your back will thank you. | Ngồi thẳng lưng lên nào, lưng bạn sẽ cảm ơn đó. | |
| 13 | You've been sitting a while. How about a short walk? | Ngồi lâu rồi đó, đứng dậy đi lại chút nhé. | |
| 14 | Breathe in... and out. Feeling lighter? | Hít một hơi thật sâu... rồi thở ra. Thấy nhẹ hơn chưa? | |
| 15 | I hope my little flame keeps your heart warm today. | Mong ngọn lửa nhỏ này sưởi ấm trái tim bạn hôm nay. | |
| 16 | You're doing great. Really. | Bạn đang làm tốt lắm, thật đó. | |
| 17 | Whatever happens today, I'm right here with you. | Dù hôm nay ra sao, mình vẫn ở đây với bạn. | |
| 18 | Proud of you for trying your best today. | Mình tự hào về bạn vì đã cố gắng hôm nay. | |
| 19 | If something's bothering you, tell me. Right-click me anytime. | Có chuyện gì buồn thì kể mình nghe nha, click chuột phải vào mình là được. | |
| 20 | Smile a little. It suits you! | Cười lên một chút nào, bạn cười xinh lắm! | |

  Xưng hô tiếng Việt: pet xưng **"mình"**, gọi user là **"bạn"** (Claude chọn; muốn "tớ / cậu" hay khác thì báo).

#### 2. Pomodoro dự định hoạt động thế nào (giải thích, thuộc mục P1 trong `TASKS.md`)
- **Pomodoro là gì:** chia thời gian làm việc thành từng "hiệp": **25 phút tập trung → 5 phút nghỉ ngắn**; sau **4 hiệp** thì **nghỉ dài 15 phút**. Mục đích: tập trung sâu trong thời gian ngắn và nghỉ đều để không đuối.
- **Bắt đầu:** chọn `Focus` trong menu chuột phải của pet, hoặc chat "bắt đầu pomodoro" / "tập trung 50 phút" (AI có thêm công cụ `start_focus`). Có thể chỉnh độ dài khi gọi bằng chat.
- **Trong 25 phút tập trung:** pet **ngồi yên** ở góc dưới màn hình (không đi lang thang, không câu quan tâm, không fact/joke), mặt bình thản. Rê chuột lên pet thì hiện số phút còn lại. Click pet vẫn phản ứng nhẹ nhưng không nhảy nhót. Cảnh báo máy (CPU / RAM) **dời tới giờ nghỉ**, riêng pin yếu vẫn báo ngay.
- **Hết giờ tập trung:** pet bật dậy, bong bóng "Time for a break! Stand up and drink some water." Bong bóng giữ tới khi user click pet (để không bị lỡ).
- **Trong giờ nghỉ:** pet chơi tự do như thường, có thể nhắc vươn vai / uống nước. Hết giờ nghỉ: "Ready for round 2?" — **chờ user click mới bắt đầu hiệp tiếp** (không tự ép làm tiếp), hoặc tự chạy tiếp nếu user chọn vậy.
- **Dừng / tạm dừng:** menu chuột phải có `Pause` / `Stop focus` khi đang chạy. Máy ngủ (gập laptop) quá giờ thì khi mở lại pet báo luôn là đã hết giờ.
- **Lưu ở đâu:** chỉ trong RAM — tắt app là mất hiệp đang chạy (giống chat). Có thể đếm số hiệp xong trong ngày ("3 pomodoros today!").
- **Khác với nhắc việc:** nhắc việc (`set_timer_reminder`) là hẹn **một lần** ("nhắc tôi uống nước sau 30 phút"); Pomodoro là **chu kỳ lặp** kèm thay đổi cách pet cư xử. Hai cái dùng chung bộ đếm giờ trong `BackgroundMonitor`.
- **Vẫn cần chốt (như đã ghi ở P1):** bật bằng menu, chat hay cả hai; độ dài mặc định (25/5/15, 4 hiệp); hết giờ nghỉ tự chạy tiếp hay chờ click; bong bóng hết giờ giữ tới khi click hay tự tắt.

#### 3. Biểu cảm mới: `cool` (ngầu)
- **User yêu cầu:** miệng **cười nhếch mép** (một khoé miệng nhếch lên, lệch một bên) + **đeo kính râm che mắt**.
- **Claude đề xuất chi tiết:**
  - Kính râm đen, hai tròng ôm theo vị trí mắt, có một vệt sáng chạy chéo qua tròng kính lúc vừa đeo. Kính là đồ vật vẽ thêm (như cái chảo của `chill`), không thay hình mắt.
  - Kính **rơi từ trên xuống** đậu vào mắt khi bắt đầu, lúc hết thì **đẩy lên** biến mất. Đeo kính nên mắt không nhìn theo chuột.
  - Lửa cháy đều, hơi ngả nhẹ người sang một bên cho "ngầu".
- **Cần chốt:** `cool` có vào nhóm hoạt ảnh ngẫu nhiên khi click không; có thêm vào danh sách cảm xúc AI chọn khi chat không (vd khi user khen pet); user có **hình tham khảo** không (như các hình 1-8 trong `docs/references/`) — nếu có thì Claude sẽ vẽ theo đúng hình.

#### 4. Thêm tính năng cho pet (Claude đề xuất, chờ user chọn; đã tránh các mục trong "Không chọn" của `TASKS.md`)

| # | Ý tưởng | Pet làm gì | Công sức | Lưu ý |
|---|---|---|---|---|
| T1 | Chào khi quay lại | User rời máy lâu (đã có bộ đo thời gian không dùng chuột/phím) rồi quay lại → pet chạy ra "Welcome back!"; lần đầu mở máy trong ngày thì chào buổi sáng | Ít | Dùng lại code ngủ gật (E2) |
| T2 | Bản tin thời tiết buổi sáng | Lần đầu thấy user trong ngày, pet báo thời tiết hôm nay, trời mưa thì nhắc mang ô | Ít | Dùng lại công cụ `weather` (Open-Meteo, không tốn quota AI); cần chốt thành phố |
| T3 | Vuốt ve pet | Rê chuột qua lại trên pet vài lần → pet nheo mắt sướng, lửa bùng nhẹ | Ít | Không cần click, rất "pet" |
| T4 | Nhắc nghỉ theo thời gian dùng máy thật | Dùng máy liên tục 60 phút không nghỉ → pet nhắc đứng dậy (thông minh hơn câu quan tâm theo giờ) | Ít | Có thể gộp vào mục 1 |
| T5 | Nhún theo nhạc | Máy đang phát nhạc (Spotify, YouTube…) → pet lắc lư theo, rê chuột thấy tên bài | Vừa | Đọc qua "Media controls" của Windows, chỉ đọc trên máy |
| T6 | Ngày lễ | Tết đội nón / lì xì, Giáng sinh đội mũ Noel, sinh nhật user có câu chúc | Vừa | Cần vẽ thêm đồ vật; ngày sinh nhật user tự nhập |

#### 5. Có nên làm pet thành một "agent" không? (Claude phân tích)
- **Hiện tại pet đã là agent một nửa:** khung chat dùng agent có công cụ (thời tiết, tìm web, trạng thái máy), nhưng **chỉ chạy khi user hỏi**. Phần còn lại (đi lại, biểu cảm, cảnh báo, câu nói) là luật viết sẵn.
- **Ba mức có thể đi tiếp:**
  1. **Agent khi được gọi (như bây giờ) + thêm công cụ:** bật Pomodoro, đặt nhắc việc, đọc file thả vào (P2), nhìn màn hình khi user bảo (N7), mở trang web / app (có hỏi xác nhận). Rẻ, an toàn, hữu ích ngay.
  2. **Agent chủ động:** cứ vài phút AI tự xem tình hình (giờ, user đang dùng app gì, thời tiết, câu chat gần đây) rồi tự quyết có nói gì / làm mặt gì. Nghe "sống" hơn nhưng: tốn quota Gemini liên tục, chậm, cần mạng, phải gửi thông tin máy (tên app, tiêu đề cửa sổ) lên Google, và AI có thể nói linh tinh / lặp.
  3. **Agent điều khiển máy:** tự mở app, sửa file, click chuột thay user. Rủi ro cao (làm sai là mất dữ liệu), không hợp một pet cá nhân.
- **Claude đề xuất:** **giữ mô hình lai.** Những gì xảy ra thường xuyên (câu quan tâm, Pomodoro, phản ứng, cảnh báo) dùng **luật viết sẵn** — miễn phí, tức thì, chạy cả khi mất mạng. AI chỉ dùng khi user chủ động (mức 1) và được thêm dần công cụ an toàn. Nếu muốn pet "thông minh" hơn mà vẫn rẻ: cho AI viết **vài câu quan tâm riêng mỗi ngày** dựa trên thời tiết / giờ (tối đa vài lần/ngày, bật tắt được) thay vì để AI chạy liên tục. Không làm mức 3.
- **Chờ user chọn** hướng nào.

### Lượt 21 (2026-11-14) — user trả lời lượt 20 (CHƯA CODE)

#### Câu quan tâm + fact/joke
- **User chốt:** **gộp** câu quan tâm với fact/joke thành một nhịp; fact/joke có thêm **bản tiếng Việt** (giống câu quan tâm); hiện **sau 5 phút** thay vì 15 phút.
- **Giải thích câu hỏi "Language đổi những gì":** pet đang nói ở 5 chỗ, hiện tất cả là tiếng Anh: (a) 20 câu phản ứng khi click, (b) 100 câu fact/joke, (c) câu quan tâm (mới), (d) cảnh báo máy ("RAM usage is at 93%…"), (e) chữ "Reminder:" khi nhắc việc. Câu hỏi là chọn `Tiếng Việt` thì đổi cả (a)-(e) hay chỉ một phần. Riêng câu trả lời của AI trong chat vẫn theo ngôn ngữ user gõ.
  - **Claude đề xuất:** đổi **cả (a)-(e)**. Fact/joke tiếng Việt **viết lại cho tự nhiên** (chơi chữ tiếng Anh dịch ra thường mất vui), đủ 100 câu như bản Anh. **Chờ user xác nhận.**
- **Giải thích "làm sao biết đang giờ tập trung":** giờ tập trung là bộ đếm Pomodoro do chính pet chạy, nên pet tự biết. Nay **Pomodoro bỏ** (xem dưới) → điều kiện này bỏ luôn. Pet vẫn im khi: đang ngủ / user đi vắng, đang cảnh báo, đang mở bong bóng chat, đang ẩn.
- **Claude đề xuất (user có thể đổi):** 5 phút tính từ câu gần nhất; trộn **xen kẽ** câu quan tâm và fact/joke (quan tâm → fact/joke → quan tâm…), mỗi loại bốc kiểu "xáo bài", câu quan tâm vẫn theo khung giờ. `config.yaml`: `ambient.interval_minutes: 5`.

#### Pomodoro
- **User:** không cần lắm (đã có cơ chế ngủ gật khi rời máy) → **bỏ Pomodoro**, chuyển sang "Không chọn" trong `TASKS.md`.

#### Nhắc việc ("nhắc tôi sau 30 phút…", "nhắc tôi lúc 11 giờ…") — cách triển khai (Claude đề xuất)
- **Hiện trạng:** đã có sẵn công cụ `set_timer_reminder` (chỉ nhận **số phút**, tối đa 24 giờ) và phần đếm giờ trong `BackgroundMonitor` (kiểm mỗi giây, tới giờ thì pet nhảy lên + bong bóng 8 giây). Đang **tắt** từ 2026-11-12 (AI được dặn trả lời "chưa đặt nhắc được").
- **Luồng chạy:**
  1. User chat "nhắc tôi lúc 11 giờ gọi cho mẹ". AI hiểu câu và gọi công cụ với `message="gọi cho mẹ"`, `at="11:00"` (hoặc `minutes=30` nếu nói "sau 30 phút").
  2. **Code tự tính giờ**, không để AI tính (AI hay tính sai giờ): `at` đã qua trong hôm nay → hiểu là ngày mai và nói rõ cho user ("11:00 sáng mai nhé"). Mỗi lần chat, AI được cho biết giờ hiện tại của máy để hiểu "tối nay", "chiều mai".
  3. Pet trả lời xác nhận trong chat: "Okay! 11:00 mình nhắc bạn gọi cho mẹ."
  4. Tới giờ: pet (đang ngủ thì thức dậy, đang ẩn thì tạm hiện) nhảy lên, bong bóng "Reminder: gọi cho mẹ" **giữ tới khi user click pet** để không bị lỡ.
- **Thêm 2 công cụ nhỏ:** "đang có nhắc gì?" → liệt kê; "huỷ nhắc lúc 11 giờ" → huỷ.
- **Máy ngủ / gập laptop qua giờ hẹn:** mở máy lên là pet nhắc ngay (kèm "trễ 10 phút").
- **Cần chốt:**
  - Lưu nhắc **chỉ trong RAM** (tắt app là mất) hay **lưu ra file** `%LOCALAPPDATA%\Lavenzure\reminders.json` (mở lại app vẫn còn, hẹn được xa hơn 24 giờ). Claude đề xuất: lưu ra file.
  - Có cần nhắc **lặp lại** không ("mỗi ngày 7h nhắc uống thuốc")? Claude đề xuất: chưa làm, để sau.
  - Bong bóng giữ tới khi click (Claude đề xuất) hay tự tắt sau vài giây; có phát **âm thanh** không.

#### Biểu cảm `cool`
- **User:** chưa có ảnh tham khảo → **Claude tự thiết kế** (theo mô tả lượt 20: kính râm rơi xuống, miệng nhếch mép một bên, vệt sáng lướt trên kính).
- **Claude tự quyết (user có thể đổi):** `cool` vào nhóm hoạt ảnh ngẫu nhiên khi click, và vào danh sách cảm xúc AI chọn khi chat (vd được khen, khoe điều gì đó).

#### Giải thích T1, T6
- **T1 "quay lại máy":** user không đụng chuột / bàn phím một lúc (đi ăn, đi họp…), sau 10 phút pet đã tự ngủ gật như hiện nay. Khi user quay lại và đụng chuột, hiện pet chỉ **thức dậy**; T1 thêm một câu chào kiểu "Welcome back! You were away 25 minutes." Chỉ chào khi vắng đủ lâu (vd từ 10 phút) để không chào liên tục.
- **T6 "ngày lễ":** vào các ngày đặc biệt pet **đeo thêm đồ** và có **câu chúc riêng** trong ngày đó, ví dụ: Tết âm lịch → khăn đỏ / cầm bao lì xì, "Chúc mừng năm mới!"; Giáng sinh → mũ Noel; Halloween → đèn bí ngô; **sinh nhật user** (user tự ghi ngày trong `config.yaml`) → mũ tiệc + "Happy birthday!" và pháo giấy. Ngày khác thì pet như bình thường.
- T1-T6 vẫn **chờ user chọn**.

### Lượt 22 (2026-11-14) — user chốt phần lớn lượt 21 (CHƯA CODE)

#### Ngôn ngữ + câu nói
- **User chốt:** chọn `Tiếng Việt` trong Settings thì **đổi hết** mọi câu pet nói (câu click, câu quan tâm, fact/joke, cảnh báo máy, chữ "Reminder:"). Chat với AI vẫn theo ngôn ngữ user gõ.
- **User chốt:** mỗi ngôn ngữ có **25 câu quan tâm + 50 câu fact/joke = 75 câu**. Fact/joke giảm từ 100 xuống 50 (Claude chọn 50 câu hay nhất của bản Anh, viết bản Việt tương ứng cho tự nhiên).
- **User chốt:** click vào pet mà ra hoạt ảnh "nói" thì câu nói **bốc ngẫu nhiên trong 75 câu đó** → bỏ danh sách 20 câu click riêng (`data/click_reactions.json`, kiểu "Ow, that tickles!"). Câu quan tâm có khung giờ thì lúc click cũng chỉ bốc câu hợp giờ.
- Nhịp tự nói: 5 phút một câu, xen kẽ câu quan tâm / fact/joke (lượt 21).
- **Thêm 5 câu quan tâm** (nối tiếp bảng lượt 20; khung *chiều* = 13-17h):

| # | English | Tiếng Việt | Khung giờ |
|---|---|---|---|
| 21 | Afternoon slump? A glass of water helps more than you think. | Buồn ngủ buổi chiều hả? Một cốc nước giúp nhiều hơn bạn nghĩ đó. | chiều |
| 22 | Remember to eat some fruit today! | Hôm nay nhớ ăn chút trái cây nha! | |
| 23 | Don't forget to message someone you love today. | Hôm nay nhớ nhắn hỏi thăm người thân nhé. | |
| 24 | A short break now will make you faster later. | Nghỉ một chút bây giờ, lát làm sẽ nhanh hơn đó. | |
| 25 | Thank you for keeping me company today. | Cảm ơn bạn đã cho mình ở bên hôm nay. | |

#### Nhắc việc
- **User chốt:** bong bóng nhắc việc **chỉ tắt khi user click vào pet**. **Không** làm lệnh liệt kê / huỷ nhắc.
- **User hỏi:** chat tự xoá sau 15 phút không nói chuyện (`memory.idle_timeout_minutes: 15`) thì nhắc việc có mất không?
  - **Trả lời:** **không mất.** Lịch sử chat và danh sách nhắc việc là **hai chỗ riêng**. Khi user chat "nhắc tôi lúc 11 giờ…", AI gọi công cụ, công cụ đưa lời nhắc vào danh sách của `BackgroundMonitor` (bộ đếm giờ chạy suốt khi app mở). Sau đó lịch sử chat bị xoá cũng không ảnh hưởng: tới giờ thì `BackgroundMonitor` tự bật nhắc, không cần AI nhớ gì nữa.
  - Thứ duy nhất làm mất lời nhắc là **tắt app / tắt máy** khi nhắc chỉ lưu trong RAM → câu hỏi lưu RAM hay ra file vẫn **chờ chốt**.
- **Còn chờ chốt:** lưu RAM hay file (Claude đề xuất file); có phát âm thanh không; nhắc lặp lại để sau (Claude đề xuất).

#### Biểu cảm `cool`
- **User đồng ý** đề xuất lượt 21 (Claude tự thiết kế; có trong nhóm click ngẫu nhiên và trong cảm xúc AI).

#### T1, T6
- **User:** T1 (chào khi quay lại máy) và T6 (đồ + câu chúc ngày lễ, sinh nhật) là tính năng hay nhưng tốn nhiều công thiết kế → **pending**, chưa làm. T2-T5 chưa được chọn.

### Lượt 23 (2026-11-14) — file nhắc việc, âm thanh, agent, ước lượng T6 (CHƯA CODE)

- **User hỏi:** lưu nhắc việc ra file thì máy có thêm một file, có bất tiện không?
  - **Trả lời:** gần như không. App **đã có sẵn** thư mục `%LOCALAPPDATA%\Lavenzure\` (đang chứa `settings.json` của Settings) → chỉ thêm `reminders.json` vào cùng chỗ, không tạo thư mục mới. Thư mục này nằm trong AppData (Windows ẩn sẵn, nơi mọi app lưu cài đặt), user không bao giờ thấy trên Desktop / Documents. File chỉ vài trăm byte, nhắc xong thì dòng đó tự xoá, hết nhắc thì file rỗng. Xoá app thì xoá luôn thư mục này.
  - **Chờ user chốt** lưu file hay RAM.
- **User chốt:** **âm thanh để sau**, làm chung với đợt thêm âm thanh cho hoạt ảnh.
- **User chốt:** **chưa làm hướng agent** (giữ như hiện tại: AI chỉ chạy khi user chat).
- **User hỏi:** thiết kế trang phục T6 có lâu không? **Claude ước lượng:**
  - **Phần khung (nhanh, ~1 lượt làm):** kiểm ngày khi mở app và lúc qua nửa đêm; ngày sinh nhật user ghi trong `config.yaml`; **ngày Tết âm lịch đổi mỗi năm** → ghi sẵn bảng ngày Tết 10 năm tới (đơn giản hơn thêm thư viện lịch âm); câu chúc riêng Anh / Việt.
  - **Phần vẽ là phần lâu.** Đồ được vẽ bằng code như cái chảo của `chill` (chảo ~230 dòng code, mất khoảng 4 lượt góp ý mới ưng). Cái khó chung: đầu ngọn lửa luôn lay động, co giãn, nghiêng theo chuyển động, nên đồ phải bám theo đúng chỗ mà không trông như dán đè.

| Đồ | Độ khó | Lý do |
|---|---|---|
| Mũ tiệc sinh nhật + pháo giấy | Dễ | Mũ hình nón đơn giản, đặt trên đầu như chảo; pháo giấy dùng lại hệ thống tàn lửa có sẵn |
| Mũ Noel (+ tuyết rơi nhẹ) | Dễ - vừa | Nón mềm có quả bông, phần chóp nên đung đưa theo chuyển động |
| Bao lì xì cầm tay (Tết) | Vừa | Pet không có tay rõ ràng (chỉ có tay lúc ngồi khúc gỗ) → phải thêm cách "cầm" |
| Khăn quàng đỏ (Tết) | Khó | Phải ôm theo thân lửa luôn đổi hình |
| Đèn bí ngô (Halloween) | Vừa | Đồ đặt cạnh pet, không phải bám theo người; Halloween không phổ biến lắm ở VN, có thể bỏ |

  - **Tổng:** khoảng **1 lượt khung + 1-2 lượt cho mỗi món dễ, 3-4 lượt cho món khó** (tính cả góp ý của user). **Claude đề xuất** nếu làm: bắt đầu với mũ tiệc + mũ Noel + bao lì xì (đều là đồ đặt trên đầu / bên cạnh), bỏ khăn quàng và Halloween ở đợt đầu.
  - T6 vẫn **pending**.

### Lượt 24 (2026-11-14) — user chốt lưu file, Claude làm các phần đã chốt (ĐÃ CODE)
- **User chốt:** nhắc việc **lưu ra file** (`%LOCALAPPDATA%\Lavenzure\reminders.json`), rồi yêu cầu làm mọi phần đã chốt ở lượt 20-23.
- **Đã làm:**
  - **Settings → Language** (English / Tiếng Việt), đổi ngay, được nhớ; mặc định `language: en` trong `config.yaml`. Đổi mọi câu pet nói: câu click, câu quan tâm, fact/joke, cảnh báo máy, chữ "Reminder:" (`src/pet_lines.py`).
  - **Pet tự nói mỗi 5 phút** (`ambient.interval_minutes: 5`, tính từ câu / click / chat gần nhất), xen kẽ câu quan tâm (`data/care_lines.json`, 25 câu như bảng lượt 20 + 22, kèm khung giờ) và fact/joke (`data/facts_jokes.json`, 50 câu chọn từ 100 câu Anh cũ + bản Việt viết lại). Bốc kiểu xáo bài, không lặp tới khi hết bộ. Không nói khi pet ẩn / ngủ, đang mở chat, đang có bong bóng giữ. Câu click "nói" bốc trong 75 câu; **xoá** `data/click_reactions.json`.
  - **Nhắc việc bật lại:** AI gọi công cụ với `minutes` hoặc `at`; code tự tính giờ; mỗi lần chat AI được cho biết giờ hiện tại của máy. Tới giờ: pet đang ẩn thì hiện ra, đang ngủ thì thức dậy và nhảy lên, bong bóng **giữ tới khi click vào pet** (chung với cảnh báo nếu có). Lỡ giờ (máy ngủ / app tắt) thì nhắc ngay khi có thể kèm "trễ N phút".
  - **Biểu cảm `cool`:** kính râm đen rơi từ trên xuống, có vệt sáng lướt qua tròng kính khi đáp, cười nhếch mép một bên, đầu hơi nghiêng; hết thì kính đẩy lên và mờ dần. Có trong phản ứng click (3 giây) và cảm xúc AI `[cool]` (khi được khen / khoe).
- **Claude tự quyết (user có thể đổi):**
  - Hẹn nhắc xa nhất **7 ngày**; "lúc 11 giờ" mà 11 giờ hôm nay đã qua thì hiểu là 11 giờ ngày mai.
  - Bong bóng câu tự nói hiện 4-9 giây tuỳ độ dài câu; khi tự nói pet làm mặt `happy` ngắn và nhép miệng.
  - Click khi đang có nhắc việc / cảnh báo thì chỉ tắt bong bóng đó (không chạy hoạt ảnh).
  - Cửa sổ Settings vẫn ghi bằng tiếng Anh (chỉ câu pet nói đổi theo Language).
- **Kiểm tra:** 140+ test tự động đều qua; chạy thử app thật ở chế độ không màn hình với Gemini thật: đổi sang tiếng Việt → câu tự nói / câu click ra tiếng Việt; chat "nhắc tôi uống nước sau 1 phút nhé" → file nhắc có lời nhắc, pet đang ẩn tự hiện ra, bong bóng "Nhắc nhở: Uống nước" vẫn còn sau 10 giây, click thì tắt và file rỗng; "nhắc tôi lúc 11 giờ gọi cho mẹ" (lúc 2 giờ sáng) → 11:00 hôm nay; "remind me tomorrow at 7:30…" → 7:30 ngày mai. **Chưa thử trên desktop thật** (pet của user đang chạy; cần tắt và mở lại pet để có tính năng mới).

### Lượt 25 (2026-11-14) — nhắc việc: hỏi giờ, huỷ nhắc, tab Reminders (ĐÃ CODE)
- **User chốt:**
  - Hẹn mà **không có giờ hoặc giờ mơ hồ** ("tối nay", "lát nữa") → gộp làm một: pet **hỏi lại kèm giờ gợi ý** ("Mấy giờ nhắc bạn? Mình đề xuất 20:00 nhé?"), user "ok" hoặc nói giờ khác thì mới đặt. Giờ gợi ý: sáng 08:00, trưa 12:00, chiều 15:00, tối 20:00, khuya 22:00, không nói gì thì 30 phút nữa (`config.yaml` `reminders.*`).
  - "Nhắc mình / nhắc tớ / nhớ báo mình…": **tin Gemini tự hiểu**, không làm bộ câu kiểm tra (chỉ thêm vài ví dụ vào hướng dẫn cho AI).
  - **Huỷ nhắc làm cả hai cách:** qua chat ("thôi khỏi nhắc nữa", "đổi sang 22h") và **tab "Reminders"** trong bong bóng chat (tên tiếng Anh), mỗi dòng có nút ✕ để gỡ. Thay quyết định lượt 22 "không làm lệnh liệt kê / huỷ".
- **Đã làm:**
  - Công cụ mới cho AI: `list_reminders`, `cancel_reminder` (theo số), `dismiss_reminder_bubble` (tắt nhắc đang hiện trên pet, giống click). Đổi giờ = huỷ cái cũ + đặt cái mới. Một nhắc duy nhất / vừa nói tới thì huỷ luôn; nhiều cái mà không rõ thì hỏi lại kèm danh sách.
  - Mỗi lời nhắc có **số** (lưu trong `reminders.json`; file cũ chưa có số tự được đánh số).
  - Bong bóng chat có 2 tab **Chat | Reminders (N)**; mở bong bóng luôn vào tab Chat; danh sách tự cập nhật khi đặt / huỷ / tới giờ.
- **Claude tự quyết (user có thể đổi):** bấm ✕ là gỡ ngay, không hỏi xác nhận; không thêm dòng xác nhận do code viết trong chat (tab Reminders đã cho thấy giờ đã đặt).
- **Kiểm tra:** test tự động đều qua; thử với Gemini thật: "nhắc mình gọi mẹ nhé" → hỏi lại, gợi ý 30 phút, "ok" → đặt; "tối nay nhắc tớ đi đổ rác" → gợi ý 20:00, "9h đi" → 21:00; "nhớ báo mình lúc 7h sáng mai…", "đừng để mình quên uống thuốc sau 45 phút" → đặt đúng; "thôi khỏi nhắc vụ đổ rác nữa" → huỷ đúng cái; "đổi giờ gọi mẹ sang 22h" → huỷ + đặt lại 22:00; chat mới "thôi không cần nhắc nữa" (3 nhắc) → hỏi cái nào. **Chưa thử trên desktop thật.**

#### Biểu cảm `chill` khi click (user hỏi)
- **Kết quả kiểm tra:** `chill` **có** trong bộ phản ứng click (10 phản ứng: happy, surprised, scared, angry, thinking, chill, yuck, cool, speak, fly; bốc thử 400 lần: chill ra 42 lần ≈ 1/10). Nhưng theo quyết định lượt 10, **khi pet đang bay trên khúc củi thì click không bao giờ ra `chill`** (chảo không đi với khúc củi). Pet bay khá nhiều (25% thời gian đi lang thang + phản ứng `fly`), nên dễ có cảm giác chill không bao giờ hiện. **Chờ user chọn** có đổi không.

### Lượt 26 (2026-11-14) — tab Reminders không cập nhật, gọn menu
- **User báo:** chat bảo pet nhắc nhưng tab Reminders không thấy gì. **Chưa sửa** (user dặn chỉ tìm nguyên nhân + hướng fix). Nguyên nhân và hướng fix: xem câu trả lời lượt 26 (chờ user chọn).
  - Log + file `reminders.json` cho thấy lần chat đó AI **không gọi công cụ đặt nhắc**, chỉ trả lời như đã đặt. Thử lại: hướng dẫn mới của lượt 25 làm Gemini flash-lite gần như không gọi công cụ nữa (1/16 lần), hướng dẫn cũ 16/16; thêm một câu "chưa gọi công cụ thì không được nói đã đặt" đưa về 16/16.
- **User chốt + đã làm:** bỏ `Hide Pet` khỏi menu khay (đã có ở menu chuột phải); khay chỉ hiện `Show Pet` khi pet đang ẩn (Claude tự quyết để còn cách gọi pet về). Bỏ vạch ngăn màu cam trong menu chuột phải của pet.

### Lượt 27 (2026-11-14) — sửa lỗi nhắc giả, giải thích `hours`, lỗi Alt+Tab
- **User chốt:** làm cả 3 hướng sửa lỗi "pet nói đã đặt nhắc nhưng không đặt" (lượt 26). **Đã làm:**
  1. Hướng dẫn cho AI nói rõ: viết chữ "đã đặt" không tạo được nhắc, phải gọi công cụ trước rồi mới báo (bỏ câu trích nguyên văn kết quả công cụ vì AI bắt chước in ra luôn). Thử với Gemini thật: 33/33, 15/15, 31/33 (2 lần trượt cùng một câu, sau đó chạy lại 33/33).
  2. Mỗi khi nhắc **thật sự** được đặt / huỷ qua chat, khung chat có một dòng nhỏ ở giữa do **code** viết: "⏰ Đã đặt nhắc: 21:00 hôm nay · đi đổ rác" (Anh / Việt theo Settings). Gỡ bằng nút × ở tab Reminders thì không có dòng này.
  3. `src/reminder_check.py`: chạy 11 tình huống (đặt, hỏi lại, huỷ) với Gemini thật, kiểm tra danh sách nhắc thật chứ không tin câu trả lời; chạy lại mỗi khi sửa hướng dẫn cho AI.
- **User hỏi:** trường `hours` trong `data/care_lines.json` làm gì, có phải gọi API xem giờ không? **Trả lời:** không gọi API; chỉ đọc đồng hồ của máy đúng lúc pet sắp nói (xem câu trả lời lượt 27).
- **User báo lỗi:** Alt+Tab thì pet bị ẩn, Alt+Tab lần nữa không chuyển được. Đang tìm nguyên nhân, **chưa sửa**.

### Lượt 28 (2026-11-14) — sửa lỗi Alt+Tab (pet không bao giờ thành cửa sổ đang dùng)
- **Nguyên nhân:** bấm hoặc kéo pet làm Windows coi pet là cửa sổ đang dùng, dù pet không có nút taskbar và không có trong danh sách Alt+Tab → Alt+Tab bị rối. Đã tái hiện bằng chuột thật (script thử trên desktop thật): trước khi sửa, bấm/kéo pet thì cửa sổ đang dùng đổi thành pet; sau khi sửa thì giữ nguyên app cũ.
- **Đã sửa:** cửa sổ pet thêm cờ `WindowDoesNotAcceptFocus` (Windows: `WS_EX_NOACTIVATE`) + `WA_ShowWithoutActivating` (`overlay_window.py`). Bấm, kéo, chuột phải (menu Chat / Idle / Hide Pet) vẫn chạy như cũ — đã thử: menu hiện, chọn Chat mở được khung chat, kéo pet đi theo chuột.
- **VS Code che mất pet:** lúc kiểm tra thấy cửa sổ VS Code đang ở chế độ "luôn nằm trên cùng" (có công cụ ghim ngoài, không phải của pet). Khi cả hai cùng "luôn nằm trên cùng" thì cửa sổ vừa được bấm sẽ nổi lên trước → VS Code che pet. User tự tắt ghim của VS Code; pet không đổi gì cho phần này.
- **Nhắc nhở đơn điệu ("Nhắc nhở: học bài"):** user báo lời nhắc chưa giống một con pet. **User chốt cách A, không cần câu dự phòng ngẫu nhiên. Đã làm:** khi đặt nhắc, AI viết thêm `line` = câu pet tự nói lúc nhắc đến giờ (giọng Lavenzure, đúng ngôn ngữ user, nhắc đúng việc); lưu cùng nhắc trong `reminders.json`, đến giờ hiện nguyên câu đó (trễ thì thêm "(trễ N phút)"). `line` là bắt buộc — AI thiếu hoặc để trống thì công cụ báo lỗi để AI gọi lại. Tab Reminders và dòng ghi chú trong chat vẫn hiện việc ngắn gọn (`message`). Chỉ nhắc cũ đã lưu trước đây (không có `line`) mới còn hiện "Nhắc nhở: <việc>". Thử với Gemini thật (`reminder_check.py`): 10/10 ca đặt/hỏi lại/huỷ qua, câu nhắc đúng giọng pet. Biểu cảm riêng cho lúc nhắc (mặt/hoạt ảnh) **để sau**: ghi vào `TASKS.md` P5.
- **Câu hỏi han tiếng Việt thiếu tự nhiên:** user gửi 6 câu, đã viết lại trong `data/care_lines.json` (bỏ "bạn cười xinh lắm" vì đoán giới tính, bỏ lối dịch từ tiếng Anh như "cho mình ở bên", "một cốc nước giúp nhiều hơn bạn nghĩ").
- **VS Code luôn nằm trên cùng:** đã gỡ ghim cửa sổ VS Code bằng `SetWindowPos(HWND_NOTOPMOST)` (không thấy công cụ ghim nào đang chạy nên chưa rõ ai ghim; nếu bị ghim lại thì dùng `Win+Ctrl+T` của PowerToys Always On Top hoặc chạy lại lệnh gỡ).

### Lượt 29 (2026-11-14) — viết lại toàn bộ fact/joke cho tự nhiên
- **User báo:** nhiều câu trong `data/facts_jokes.json` cringe và thiếu tự nhiên (ví dụ "đèn ngủ... có cá tính", "đốt calo bằng cách tồn tại", "mẹo an toàn... trừ mình ra"). Yêu cầu tập trung vào fact về lửa dễ hiểu ngay hoặc câu thể hiện cá tính; check cả Anh lẫn Việt.
- **Đã làm:** viết lại cả 50 câu mỗi ngôn ngữ (vẫn đủ 50 vì test kiểm tra số lượng): **25 fact về lửa + 25 câu cá tính**. Bỏ hết các câu đố "Vì sao ngọn lửa...?", knock-knock và chơi chữ gượng. Bản Anh và bản Việt viết riêng cho tự nhiên, không dịch từ nhau. Sửa vài fact sai/mơ hồ (tiếng nổ lách tách không phải do "không khí bị nhốt"; "chỗ nóng nhất ngay trên chân xanh"; "lửa nóng nhất gần như vô hình"; "tia lửa bằng hạt cát gây cháy rừng"). Thêm fact mới: gỗ không tự cháy, ngọn nến trong không trọng lực, Mặt trời không "cháy", lốc lửa, đuốc Olympic, chảo dầu cháy không tạt nước...
### Lượt 30 (2026-11-14) — soát lại fact/joke lần 2, câu quan tâm còn 20 câu
- **User chốt:** câu quan tâm giảm còn **20 câu mỗi ngôn ngữ** (user tự sửa `data/care_lines.json`) → tổng câu click "nói" là 20 + 50 = **70 câu**. Đã cập nhật test, docstring và tài liệu cho khớp.
- **User góp ý 7 câu fact chưa ổn** (bếp gas xanh, nến vàng, gỗ không tự cháy, lon nhôm, phượng hoàng, bonfire, lửa lên dốc) và nhờ soát lại cả bản Việt lẫn Anh; cho phép dùng fact không liên quan lửa và thêm emoticon `-.-` `^.^` `:3` `:>`.
- **Đã làm:** viết lại các câu đó cho gần lời nói hơn (bếp gas + nến gộp thành một câu, bỏ chữ "cháy rất hết"/"hong khô"); bỏ phượng hoàng và bonfire (không phải fact kiểm chứng được / hơi rợn). Thay bằng: mẹo thắp lại nến qua làn khói, lính cứu hỏa dùng lửa dập lửa, mật ong không hỏng, đốt củi chỉ còn ~1% tro, người nhìn màn hình chớp mắt ít một nửa. Bỏ câu "khói bay lên vì khí nóng nhẹ" (nhạt) và câu "nấu chín làm não to" (chỉ là giả thuyết). Giữ nguyên 2 câu đầu bản Việt mà user đã tự sửa. Thêm emoticon vào ~10 câu mỗi ngôn ngữ, chủ yếu câu cá tính. Vẫn 25 fact + 25 câu cá tính = 50.

### Lượt 31 (2026-11-14) — biểu cảm riêng khi nhắc lịch (CHỈ CHỐT, CHƯA CODE)
- **User hỏi:** nên hiện emoji gì khi nhắc nhở, cần một biểu cảm riêng. Claude tra emoji "reminder": ⏰ phổ biến nhất, 🔔 quá chung (lẫn với cảnh báo máy), 🎗️ tên đúng nhưng không ai hiểu, 📌 hợp ghi chú hơn giờ hẹn.
- **User chốt:** biểu tượng là **⏰ đồng hồ báo thức**; đồng hồ **rung liên tục đến khi user click** vào pet thì mới biến mất. Chi tiết thiết kế (mood `REMIND` + `AlarmClockProp`) ghi ở `TASKS.md` mục P5; chờ user nói bắt đầu code.

### Lượt 32 (2026-11-14) — ĐÃ CODE P5 (biểu cảm nhắc lịch) và P3/T1 (chào khi quay lại)
- **User:** code P3 (T1) và P5; lưu ý khi click lúc pet đang nhắc thì đồng hồ rút đi và pet chớp mắt cười ~1 giây kiểu "ok nhé".
- **P5 đã làm:** mood `REMIND` + `AlarmClockProp` (⏰ mặt kem, vỏ nâu đỏ, chuông + chân xanh ngọc). Đồng hồ nảy vào, **rung liên tục** tới khi click (kèm vạch "kring" hai bên nhấp nháy, búa gõ qua lại, kim giây nhích mỗi giây). Pet **đứng yên** tại chỗ trong lúc nhắc (trạng thái `REMIND`, ưu tiên ngay dưới cảnh báo máy), đang ngủ thì thức dậy. Click → đồng hồ thu nhỏ biến mất (kèm làn "poof") + mood `OK`: mắt nhắm "^ ^" cười, gật nhẹ, 1 giây; rồi pet đi lại bình thường (hoặc ngủ tiếp nếu đang Idle). AI tắt nhắc (`dismiss`) cũng vậy.
- **Hai điểm "còn mở" Claude tự chọn:** đồng hồ **lơ lửng bên phải** đầu pet (pet không có tay, vẽ tay cầm sẽ lệch phong cách); rung **6 lần/giây**, 4 giây đầu nghiêng 11° rồi dịu xuống 6° để để lâu không khó chịu. Đang có cảnh báo máy thì mặt cảnh báo thắng nhưng đồng hồ vẫn rung; một click tắt cả hai.
- **T1 đã làm:** khi pet đã ngủ gật (không đụng máy ≥ 10 phút) và user quay lại, pet thức dậy rồi ~1 giây sau cười và nói (theo ngôn ngữ Settings, 3 cách nói mỗi ngôn ngữ), vd "Welcome back! You were away for 25 minutes." / "Mừng bạn quay lại! Bạn đi vắng 25 phút đó." Thời gian tính từ lần đụng chuột/phím cuối: dưới 60 phút thì làm tròn phút; từ 60 phút trở lên **chỉ nói số giờ tròn** kèm "over" (user chốt sau: 1h15 hay 1h45 đều là "Welcome back! You were away for over 1 hour." / "... hơn 1 tiếng"). Không chào khi pet đang ẩn, đang Idle (vẫn ngủ), đang mở chat, hoặc đang có bong bóng nhắc / cảnh báo chờ click. Không làm phần "chào buổi sáng lần đầu trong ngày" (đã có câu quan tâm buổi sáng).
- **Đã kiểm:** test tự động (behavior, user_activity, pet_lines) + chạy thử app thật offscreen (nhắc → đứng yên + đồng hồ → click → OK → đi tiếp; nhắc đánh thức pet đang ngủ; ngủ gật 25 phút → quay lại → câu chào). **Chưa thử trên desktop thật** (cần khởi động lại pet).

### Lượt 33 (2026-11-14) — gọn tài liệu, bỏ CONTEXT.md, thêm skill `pet-animation`
- **Quyết định (user):** xóa `docs/CONTEXT.md`, chỉ tập trung `CLAUDE.md`; gom mọi hướng dẫn tạo animation vào một skill.
- **Đã làm:** `CLAUDE.md` viết lại gọn (mục Locked decisions thay cho bảng quyết định của CONTEXT; phần mô tả chi tiết `face.py` / props / renderer lửa chuyển sang skill). Sửa chỗ ghi sai `chat.idle_timeout_minutes` thành `memory.idle_timeout_minutes`, và đường dẫn repo mới `D:\workspace\Repo\pet`. README, `implementation_plan.md` không còn trỏ tới CONTEXT.md.
- **Skill `.claude/skills/pet-animation/`** (nằm trong repo): `SKILL.md` (mô hình 4 lớp, định hướng nghệ thuật user đã chốt / đã chê, quy trình làm + kiểm tra), `references/` (thêm mood, prop, dò hình mẫu "copy y hệt", chuyển động + lửa), `scripts/` (`render_sheet.py` render nhiều mood thành 1 ảnh để so với ảnh mẫu, `crop_grid.py` phóng to ảnh mẫu kèm lưới tọa độ để dò, `snap_frames.py` chụp khung hình cố định để chứng minh refactor không đổi hình).
- **Trạng thái:** đã làm; skill chưa chạy thử với một yêu cầu animation thật (cần user thử và góp ý).

### Lượt 34 (2026-11-15) — chốt hướng đóng gói và phát hành bản đầu tiên v0.1.0 (CHỈ CHỐT, CHƯA CODE)
- **User chốt:**
  1. **v0.1.0 chỉ cho Windows.** macOS làm sau (hiện user không có máy Mac để thử); Linux chưa bàn.
  2. **Khóa API nhập trong Settings**, app tự kiểm tra rồi chạy luôn, lưu bằng **`keyring`** (Windows Credential Manager). Bản đóng gói **không kèm file `.env`**.
  3. **Tên app và pet luôn là `Lavenzure`** (file `Lavenzure.exe`, tag, tên file tải về). Calcifer chỉ là nhân vật tham khảo, không dùng trong tên sản phẩm.
  4. **Phát hành công khai, miễn phí, không thu phí** → user không lo bản quyền. Quyết định này **thay** dòng cũ "chỉ dùng cá nhân, không phân phối" trong `CLAUDE.md` (đã sửa) và `README.md` / `README_vi.md` (**chưa sửa**, làm ở F7). Vẫn giữ: không dùng asset gốc của phim (nhân vật vẽ hoàn toàn bằng code).
- **Quy tắc đặt phiên bản (Claude đề xuất, user đồng ý):** SemVer `MAJOR.MINOR.PATCH`, tag git có chữ `v`.
  - `fix` → PATCH, `feat` → MINOR, thay đổi phá vỡ (vd đổi định dạng `settings.json` / `reminders.json` mà bản cũ không đọc được) → MAJOR. Khi còn `0.x` thì thay đổi phá vỡ chỉ tăng MINOR. Repo đã dùng Conventional Commits nên số cần tăng suy ra được từ commit.
  - Bản đầu tiên **`v0.1.0`** (số `0.x` = còn đang thay đổi nhiều). Bản thử trước khi chốt: `v0.1.0-rc.1`. Lên `1.0.0` khi user thấy đủ ổn định.
- **Cơ chế phiên bản ↔ branch (trunk-based, vì chỉ một người làm):**

  | Branch | Phiên bản | Publish? |
  |---|---|---|
  | `main` | luôn ở trạng thái phát hành được; **chỉ tag `vX.Y.Z` đặt trên `main`** mới sinh bản release | Có |
  | `feat/*`, `fix/*` | bản dev tự sinh `0.1.1.dev3+g<mã commit>` (số commit kể từ tag gần nhất) | Không, chỉ để thử |
  | `release/0.x` | chỉ tạo khi cần vá bản cũ trong lúc `main` đã đi xa | Có, hiếm |

  - **Nguồn sự thật duy nhất là git tag** — không sửa số phiên bản bằng tay trong code. Lúc build, script chạy `git describe --tags --match "v*"` và ghi `src/_version.py` (git-ignored). Chạy từ source (không có file đó) thì app tự hỏi `git describe`, không được thì ghi `dev`.
  - Số phiên bản hiện ở **chân cửa sổ Settings** và **tooltip khay** ("Lavenzure v0.1.0").
- **Khóa API trong Settings — thiết kế:**
  - **Nơi lưu:** `keyring`, service `Lavenzure`, hai mục `gemini_api_key` và `tavily_api_key`. **Không có đường lùi ghi chữ thường ra file**: keyring lỗi thì báo lỗi. Cài đặt thường vẫn ở `%LOCALAPPDATA%\Lavenzure\settings.json` (đã có `user_settings.app_data_dir()`), **không** thêm thư viện thư mục mới ở bước này (Windows-only).
  - **Thứ tự đọc key:** biến môi trường / `.env` (chỉ để dev, ghi đè) → keyring. Khi key đang bị ghi đè từ môi trường thì Settings ghi "đang dùng key từ môi trường".
  - **Tự kiểm tra khi bấm Lưu**, chạy ở luồng phụ (không chặn UI): Gemini → liệt kê model (`GET .../v1beta/models`, bằng `requests`); Tavily → một lần tìm kiếm nhỏ nhất (`max_results=1`). Kết quả hiện ngay cạnh ô nhập: hợp lệ / sai key / lỗi mạng / hết quota. **Chỉ lưu khi hợp lệ**, lưu xong dùng ngay, **không cần khởi động lại**.
  - **Giao diện:** ô nhập ẩn ký tự (có nút hiện), liên kết tới Google AI Studio để lấy key Gemini miễn phí; **không bao giờ ghi key vào log**. Tavily là tùy chọn.
  - **Phải sửa trong code:** `config.GEMINI_API_KEY` / `TAVILY_API_KEY` đang đọc **một lần lúc import** (`config.py:28-29`; `graph.py:115,120`; `reminder_check.py:120`) → đổi thành hàm đọc mỗi lần dùng. Client Gemini đã tạo lười (lúc chat đầu tiên), nhưng cần dựng lại khi key đổi. Client Tavily đang tạo lúc import (`web_search.py:17`) → tạo khi dùng. Lời báo lỗi trong `agent/errors.py` đang bảo "thêm GEMINI_API_KEY vào file .env" → đổi thành chỉ tới Settings.
  - **Lần đầu chưa có key:** pet vẫn chạy bình thường; chat báo cần key và chỉ đường tới Settings. Thiếu key Tavily thì giữ cách hiện tại (công cụ `web_search` trả "chưa cấu hình"; không gỡ/đăng ký lại công cụ cho đơn giản) — *Claude tự quyết, user có thể đổi.*
  - *Claude tự quyết:* lỗi mạng lúc kiểm tra thì **không lưu**, báo thử lại sau.
- **Đóng gói (PyInstaller):**
  - `--onedir --windowed` (không dùng `--onefile`: khởi động chậm vì phải giải nén mỗi lần, hay bị antivirus báo nhầm); tên `Lavenzure.exe`, có icon.
  - Đưa vào gói: `config.yaml` (giá trị mặc định, chỉ đọc), `data/`, `assets/flame/`, shader GLSL. Cần hàm đường dẫn tài nguyên (`sys._MEIPASS` khi chạy bản đóng gói) thay cho chỗ nào đang dùng `ROOT_DIR`. Dữ liệu của user vẫn ở `%LOCALAPPDATA%\Lavenzure` (không đổi). Thêm hidden import cho backend Windows của `keyring`. **Không** kèm `.env`, `docs/`, tests.
  - Phải thử trên bản đóng gói thật: shader OpenGL, plugin Qt, khay, `single_instance`, Settings, chat với key nhập trong Settings.
  - **Build trên Windows** (`.venv-win` hoặc CI), không build trong WSL.
  - **SmartScreen / antivirus:** file `.exe` chưa ký sẽ bị Windows cảnh báo ("Windows protected your PC" → More info → Run anyway), thỉnh thoảng antivirus báo nhầm. Chưa mua chứng chỉ ký. README phải nói rõ điều này và kèm mã SHA256 của file zip.
- **Phát hành tự động (CI):** `.github/workflows/release.yml`, chạy khi push tag `v*`, trên `windows-latest`: cài deps → `pytest` → build → nén `Lavenzure-<ver>-win-x64.zip` + file SHA256 → tạo GitHub Release (ghi chú tự sinh từ commit; tag có `-rc` thì đánh dấu pre-release). Sau này thêm macOS bằng cách thêm job cho cùng tag.
- **macOS / Linux (để sau, đã nghiên cứu ở `TASKS.md` mục "Nghiên cứu — macOS / Linux"):** khả thi, nhưng khó nằm ở hành vi overlay chứ không phải đóng gói. **Chưa tạo lớp `platform/` bây giờ** (không có máy để thử thì tách trừu tượng chỉ là đoán mò; chỉnh so với đề xuất ban đầu của Claude). Phần chuẩn bị sẵn đã có: `pywin32` chỉ dùng ở `autostart/install_startup.py`, `keyring` chạy trên cả ba hệ điều hành.
- **Thứ tự làm:** xem `implementation_plan.md` giai đoạn F (F1 khóa API → F2/F3 phiên bản + đường dẫn → F4 PyInstaller → F5 CI → F6 tài liệu). Chờ user nói bắt đầu code.
- **User chốt thêm (cùng ngày):**
  - **Autostart:** mặc định **tắt**; người dùng tự bật / tắt được trong Settings như các app hiện nay (công tắc "Start with Windows"). Việc này thay C3 và "F7 Task Scheduler" cũ: Claude đề xuất cách làm là ghi một dòng vào khóa đăng ký `HKCU\Software\Microsoft\Windows\CurrentVersion\Run` (không cần quyền admin, tự hiện trong Task Manager → Startup và Windows Settings → Apps → Startup, nơi người dùng cũng tắt được). Dùng `winreg` có sẵn của Python nên `pywin32` có thể bỏ hẳn. Bản dev vẫn dùng `install_startup.py` cho tới khi làm xong.
  - **Chuyển repo `lavenzure-pet` sang public khi hoàn thành xong phiên bản đầu tiên** (v0.1.0), không phải trước đó.
  - **Biểu tượng:** app **đã có icon ở khay hệ thống** (cạnh đồng hồ). Còn icon trên desktop / Start Menu thì chỉ có nếu làm file cài đặt.
  - **Không mua chứng chỉ ký mã** cho v0.1.0 (user đồng ý): README hướng dẫn bấm "More info → Run anyway" khi Windows hiện hộp cảnh báo xanh.
  - **v0.1.0 chỉ phát hành file zip** (giải nén, bấm đúp `Lavenzure.exe`). File cài đặt `Lavenzure-Setup.exe` (Inno Setup: Start Menu, icon desktop, gỡ cài đặt) **để sau**.
  - **Cập nhật tự động kiểu VS Code — làm sau khi xong v0.1.0** (chỉ ghi lại, chưa thiết kế sâu). Ý user: mở app thì app tự biết có bản mới; user bấm nút **Update** thì app tự tải bản mới và ghi đè bản cũ. Hướng Claude đề xuất (chờ chốt khi bắt đầu làm): (1) lúc mở app, một luồng phụ hỏi trang Releases của GitHub xem bản mới nhất, so với số phiên bản đang chạy (bỏ qua bản `-rc`); (2) có bản mới thì hiện thông báo + nút **Update** (Settings và/hoặc bong bóng của pet); (3) bấm thì tải file zip về, kiểm tra mã SHA256 khớp với file đã công bố; (4) Windows không cho `.exe` đang chạy tự ghi đè chính nó, nên cần một chương trình nhỏ riêng: app tự thoát, chương trình đó thay thư mục cũ bằng bản mới rồi mở lại app; (5) dữ liệu người dùng ở `%LOCALAPPDATA%\Lavenzure` không bị đụng tới. Cần repo **public** để hỏi GitHub mà không cần đăng nhập. Phần chuẩn bị sẵn từ v0.1.0: số phiên bản theo tag, tên file zip cố định `Lavenzure-<ver>-win-x64.zip`, file SHA256 đi kèm mỗi bản release.
  - **Tài liệu `.md` không được đóng gói:** PyInstaller chỉ lấy các module Python được import cộng với những file ta liệt kê (`config.yaml`, `data/`, `assets/flame/`, shader); `docs/`, README, `CLAUDE.md`, `tests/`, `.claude/` đều không có trong gói. Chỉ khi muốn thì mới thêm `README.txt` + `LICENSE` ngắn vào zip.

### Lượt 35 (2026-11-15) — ĐÃ CODE các phần đã chốt ở lượt 34 (F1-F7), thêm OpenAI, sửa bong bóng, rút gọn README
- **User:** "code các phần đã chốt trong DECISION_LOG để publish phiên bản đầu tiên lên github", kèm 3 yêu cầu: (1) rút gọn `README.md` (phần giới thiệu + tính năng chỉ giữ cái quan trọng nhất), (2) thêm cơ chế nhập `OPENAI_API_KEY` (sửa code + README), (3) bong bóng thông báo 5 phút một lần bị to quá.
- **OpenAI (user chốt qua hỏi đáp):** là **nhà cung cấp thay thế** — Settings có mục **Chat AI = Gemini / OpenAI** (mặc định Gemini, lưu ở `settings.json` khóa `provider`); chỉ hiện ô nhập key của nhà cung cấp đang chọn; Tavily vẫn tùy chọn. Model OpenAI mặc định **`gpt-4o-mini`** (`llm.openai_model` trong `config.yaml`). Đổi nhà cung cấp hoặc lưu key mới thì agent dựng lại ở tin nhắn kế tiếp (không cần khởi động lại). Thư viện `langchain-openai`.
- **F1 đã làm:** `api_keys.py` (đọc key khi cần: biến môi trường/`.env` đè → `keyring`; không có đường lùi ghi chữ thường), `agent/key_check.py` (Gemini/OpenAI: liệt kê model; Tavily: tìm 1 kết quả; key gửi bằng header, không bao giờ nằm trong URL/log; chỉ lưu khi hợp lệ; lỗi mạng/hết quota thì **không lưu**), `ui/api_key_panel.py` (ô ẩn ký tự + Show, Save, Remove, kiểm tra ở luồng phụ, báo "đang dùng key từ môi trường" khi bị đè). `config.GEMINI_API_KEY`/`TAVILY_API_KEY` bỏ hẳn; Tavily tạo client khi dùng; lời báo lỗi trong `agent/errors.py` chỉ tới Settings (và không còn nhắc riêng Gemini vì giờ có hai nhà cung cấp). Test không bao giờ đụng Credential Manager thật (`tests/conftest.py` giả `keyring`).
- **F2 đã làm:** `version.py` (đọc `src/_version.py` do `scripts/write_version.py` sinh lúc build; chạy từ source thì hỏi `git describe`; không có thì `dev`), hiện ở chân Settings và tooltip khay ("Lavenzure v0.1.0"). Nhánh có commit sau tag thành `0.1.1.dev3+g<mã>`.
- **F3 đã làm:** `paths.py` `resource(...)` (`sys._MEIPASS` khi đã đóng gói) cho `config.yaml`, `data/`, `assets/flame/`. Shader GLSL nằm sẵn trong code Python nên không cần file riêng.
- **F7 đã làm:** công tắc **Start with Windows** (mặc định tắt) ghi/xóa giá trị `Lavenzure` trong `HKCU\...\Run` bằng `winreg`; đọc lại từ đăng ký mỗi lần mở Settings, và coi là "tắt" khi user tắt trong Task Manager (`StartupApproved`). Xóa `install_startup.py`, bỏ `pywin32` khỏi `requirements.txt`.
- **F4 / F5 / F6 đã làm:** `lavenzure.spec` + `scripts/build.py` (PyInstaller onedir, icon `assets/icon/lavenzure.ico` vẽ từ chính nhân vật bằng `scripts/make_icon.py`, ra `dist/Lavenzure-<ver>-win-x64.zip` + `.sha256`); `.github/workflows/release.yml` (tag `v*` → ruff + pytest + build + GitHub Release, tag có `-` là pre-release); README / README_vi viết lại gọn (giới thiệu 1 đoạn, 6 tính năng chính, mục Tải về + SmartScreen + SHA256, nhập key trong Settings, giấy phép); `CLAUDE.md` cập nhật.
- **Giấy phép (Claude tự chọn, user nên xem lại):** thêm `LICENSE` **MIT**, tên chủ bản quyền "ArrayPowerPlay" (tên GitHub của user). Chưa quyết: có kèm `README.txt` trong zip không (hiện zip chỉ kèm `LICENSE`).
- **Sửa lỗi bong bóng (user báo "to quá"):** nguyên nhân là `SpeechBubble` dùng lại một cửa sổ cho mọi câu; sau một câu dài (4 dòng) thì câu ngắn kế tiếp vẫn giữ chiều cao cũ → bong bóng to, trống. Đã sửa (`_fit` bỏ giới hạn kích thước cũ trước khi đo), có test; câu 71 ký tự giờ cao 46 px thay vì 78 px.
- **Chưa làm (cần user):** đẩy tag `v0.1.0-rc.1` rồi `v0.1.0` (tạo bản phát hành công khai), đổi repo sang public (F9), thử bản đóng gói trên desktop thật (xem `TEST_CHECKLIST.md`).

### Lượt 36 (2026-11-15) — chuyển quản lý thư viện sang `uv` (`uv.lock`), bỏ `requirements.txt`
- **User:** CI chạy `pip install -r requirements...` là chưa chuẩn, nên dùng `uv sync` với `uv.lock` và bỏ `requirements.txt`; việc ghim Python 3.13 để Claude tự chọn; user đã cài `uv` trên Windows.
- **Đã làm:** `pyproject.toml` có `[project]` (thư viện + nhóm `dev` gồm pytest, ruff, pyinstaller), `requires-python = ">=3.13"`, `.python-version` = 3.13, `uv.lock` (84 gói, ghim đúng phiên bản), `[tool.uv] package = false` (app không phải gói cài đặt; số `version` trong file chỉ là chỗ giữ chỗ, số thật vẫn lấy từ git tag). Xóa hai file `requirements*.txt`. `release.yml` dùng `astral-sh/setup-uv` + `uv sync --frozen` + `uv run --frozen ...`; thêm `ci.yml` chạy ruff + pytest mỗi lần push lên `main` / pull request. README, README_vi, CLAUDE.md đã sửa lệnh.
- **Đã kiểm:** tạo môi trường mới tinh từ `uv.lock` → ruff sạch, 245 test qua. **Chưa đụng `.venv-win` đang chạy** (pet của user dùng nó; Windows khóa file `.pyd` đang mở): khi user tắt pet thì chạy `UV_PROJECT_ENVIRONMENT=.venv-win uv sync` (hoặc `uv sync` để có `.venv` mới).
- **Ghi chú:** `uv add <gói>` để thêm thư viện, rồi commit cả `pyproject.toml` và `uv.lock`. Python 3.13 vì build và bản phát hành đều dùng 3.13.

### Lượt 37 (2026-11-15) — lời báo lỗi theo ngôn ngữ, Settings có thanh cuộn, phát hành v0.1.0
- **User:** thử `rc.1` chạy được; yêu cầu (1) thông báo thiếu API key phải theo ngôn ngữ đang chọn, (2) cửa sổ Settings quá dài → thu ngắn, có thanh cuộn, (3) phát hành bản chính thức.
- **Đã làm:** `agent/errors.py` có đủ 7 lời báo lỗi bằng cả **tiếng Anh và tiếng Việt**, chọn theo Settings > Language (`friendly_error(exc, language)`; ngôn ngữ lạ → tiếng Anh); `AgentWorker` nhận ngôn ngữ từ `PetLines`. Settings: cao tối đa 540 px (hoặc thấp hơn nếu màn hình nhỏ), phần tùy chọn nằm trong `QScrollArea`, tiêu đề ở trên và dòng "phiên bản + Close" ở dưới luôn hiện. Giao diện Settings vẫn chỉ có tiếng Anh (chưa ai yêu cầu dịch).
- **Phát hành:** tag `v0.1.0` trên `main` (xem `implementation_plan.md` F4-F5). Repo đã ở chế độ public từ trước khi tag.

### Lượt 38 (2026-11-15) — trang phục Giáng sinh: chốt mũ Noel kiểu (a), làm mặt `normal` trước để duyệt
- **User hỏi (đầu lượt):** nghiên cứu cách làm trang phục Giáng sinh khả thi nhất, đồng bộ ở mọi biểu cảm và đủ đẹp. **Claude đề xuất:** mũ Noel **gắn theo vị trí mắt** (như kính `cool`, chảo `chill`), chóp mũ mềm đung đưa theo chuyển động, tuyết rơi, câu chúc EN/VI; bỏ khăn quàng / cầm đồ / đổi màu lửa. Ảnh thử thô ở `docs/references/_xmas_mock.png`.
- **User chốt:** (a) **mũ to, che đỉnh, lửa chỉ liếm ra hai bên**; **câu chúc Giáng sinh để sau**; các đề xuất khác đồng ý; **`chill` (chảo) bỏ, không ghép mũ** → trong lúc `chill` pet cất mũ, hết `chill` thì đội lại; **chỉ làm biểu cảm `normal` trước để duyệt**; mũ phải **cách mắt một chút** (ảnh thử cũ sát mắt quá).
- **Đã làm:** `src/overlay/outfits.py` `SantaHatProp` (vành lông trắng có gợn, thân mũ đỏ, chóp mềm gập sang phải, quả bông). Vành mũ cách đỉnh mắt `HAT_GAP` = 0,24 R. Chóp mũ đung đưa theo chuyển động của cửa sổ (đi sang phải thì chóp rủ xuống phía sau, đi sang trái thì bay ra; nhảy / tiếp đất thì nảy), quả bông lắc theo sau một nhịp. Đội mũ thì lửa thấp đi 15% (`HAT_FLAME_DIP`) để đỉnh lửa không thò lên khỏi mũ. Mũ rơi từ trên xuống khi đội, bay lên và mờ dần khi cất. Bật bằng `FlameCharacter.set_santa_hat(True)`; `character_preview.py` có nút **Santa hat on / off**. App **chưa** tự bật mũ (chưa có kiểm tra ngày, công tắc Settings, tuyết, câu chúc).
- **Chi phí:** vẽ mũ ~0,5-0,8 ms/khung (mặt ~1 ms), cả khung ~3,5 ms ở scale 0.75, trong ngân sách. Phần đứng yên (thân mũ, vành, quả bông) vẽ sẵn thành ảnh một lần; chỉ phần chóp mũ vẽ lại mỗi khung.
- **Chờ user:** duyệt mũ ở biểu cảm `normal`. Sau đó mới chỉnh các biểu cảm khác (`sleep`, `remind`, `scared`...), tuyết, kiểm tra ngày + công tắc, rồi câu chúc.

### Lượt 39 (2026-11-15) — đổi sang KHĂN LEN, bỏ mũ; tuyết rơi; biểu cảm chúc mừng; Settings chọn trang phục (CHỈ CHỐT, CHƯA CODE)
- **User góp ý mũ lượt 38:** "trông cũng ok nhưng không tự nhiên, không giống đội mũ"; hỏi khăn len có khả thi hơn không. **Claude (qua một agent phụ) nghiên cứu và làm bản thử** (không sửa code app): mũ che mất lưỡi lửa (phần làm nên ngọn lửa) nên nhìn như dán lên; mũ cải tiến (vành cong, đội lệch, lửa liếm quanh mũ qua shader) khá hơn nhưng vẫn che lửa. **Khăn len khả thi hơn và tự nhiên hơn:** phần dưới thân lửa ổn định, code tính được chính xác bề ngang thân ở mọi khung hình (hàm `body_half_width()` trong bản thử), nên khăn ôm khít ở mọi biểu cảm; lửa giữ nguyên. Ảnh: `docs/references/_xmas2_real_size.png`, `_xmas2_zoom.png`, `_xmas2_scarf.png`. Bản thử: `.scratch/xmas2/scarf2.py` (khăn), `proto.py` (`body_half_width`, shader thử), `final.py` (vẽ ảnh so sánh). Lời khuyên của Claude ở lượt 23 ("khăn quàng khó vì thân lửa đổi hình") là **sai** với vị trí đặt khăn.
- **User chốt:**
  1. **Làm khăn len**, **xóa mũ Noel** (gỡ hẳn `SantaHatProp` / `src/overlay/outfits.py` phần mũ, `set_santa_hat`, `HAT_FLAME_DIP`, test mũ, nút "Santa hat on / off" trong preview).
  2. **Màu khăn như bản reference trong docs** = khăn đỏ sọc trắng ở `docs/references/_xmas2_scarf.png` (bản thử `.scratch/xmas2/scarf2.py`: `RED (212,34,48)`, `RED_D (160,20,38)`, sọc `(255,246,232)`).
  3. **Mặt nhích lên một chút khi quàng khăn** (như lúc ngồi trên khúc gỗ; bản thử nhích 0,2 R).
  4. **Riêng `scared`:** khi quàng khăn thì **thân pet dài ra (cao hơn) một chút** để cái miệng to vẫn vừa người — **không được thu nhỏ miệng** (thu nhỏ là mất biểu cảm chuẩn).
  5. **Biểu cảm nhắc nhở (`remind`, đồng hồ báo thức) cũng phải có khăn** — cần thiết kế cho khớp (đồng hồ, khăn, mặt không chạm nhau).
  6. **Tuyết rơi**: làm sau khi khăn được duyệt (đề xuất cũ: hạt tuyết chạm lửa thì tan "xèo").
  7. **Câu chúc Giáng sinh là một biểu cảm riêng** (biểu cảm "chúc mừng" dùng chung: sau này chúc sinh nhật, chúc Tết chỉ đổi dòng chữ). Dòng chữ chúc **to hơn** bong bóng thường, **format đẹp hơn**, có **emoji cây thông Noel 🎄**. Chữ có EN và VI theo Settings > Language.
  8. **Settings có mục trang phục:** `Normal outfit` / `Xmas outfit`.
- **Thứ tự code và duyệt (user yêu cầu duyệt từng bước):** (1) gỡ mũ; (2) khăn ở `normal` → **user duyệt**; (3) khăn ở các biểu cảm còn lại, gồm `scared` dài người và `remind` → **user duyệt**; (4) tuyết rơi → **user duyệt**; (5) biểu cảm chúc mừng + câu chúc Giáng sinh; (6) mục Outfit trong Settings.
- **Còn mở (hỏi user khi tới bước đó):** khăn cần chỉnh nút thắt (bản thử còn giống cái hộp) và đuôi khăn đung đưa mạnh hơn khi đi; đuôi khăn phải ngắn, chĩa sang bên (dài quá trông như chân). Tuyết chỉ có khi bật Xmas outfit hay riêng một công tắc? Câu chúc hiện khi nào (khi bật app trong ngày lễ, khi click, mỗi ngày một lần...)? Outfit có tự bật theo ngày (vd. tháng 12) hay chỉ chọn tay trong Settings? Kiểm tra trên nền sáng.

### Lượt 40 (2026-11-15) — trả lời câu hỏi mở của lượt 39; nghiên cứu vật thay khúc gỗ khi bay (CHƯA CODE)
- **User chốt (trả lời các câu hỏi mở của lượt 39):**
  1. **Câu chúc là một biểu cảm độc lập**, hiện **ngẫu nhiên như các biểu cảm hiện có** (giống lúc pet cười, lúc nhảy): nằm trong nhóm biểu cảm ngẫu nhiên (click trái / lúc rảnh), không có lịch riêng. Claude hiểu: câu chúc Giáng sinh chỉ có trong nhóm ngẫu nhiên khi bật Xmas outfit (sẽ hỏi lại user lúc code).
  2. **Tuyết chỉ rơi khi bật Xmas outfit** (không có công tắc riêng).
  3. **Outfit chọn tay** trong Settings (không tự đổi theo ngày).
  4. **Khi bay (ngồi trên khúc gỗ / vật thay thế) vẫn phải thấy khăn len.**
- **User hỏi:** khi bật Xmas outfit thì thay khúc gỗ bằng gì: xe trượt tuyết, Candy Cane hay hộp quà? Lựa chọn nào khả thi nhất? **Claude vẽ thử thô** (`.scratch/xmas3/ride.py`, dùng khăn bản thử): `docs/references/_xmas3_ride_zoom.png`, `_xmas3_ride_real_size.png` (từ trái sang: khúc gỗ hiện tại / hộp quà / kẹo gậy / xe trượt tuyết).

| Vật | Khả thi | Ưu | Nhược | Công sức |
|---|---|---|---|---|
| **Hộp quà** | **Dễ nhất** | Ngồi đúng chỗ khúc gỗ đang ngồi (cùng độ cao, lửa vẫn "thả tay" lên mép nắp như với khúc gỗ); đối xứng nên bay trái hay phải đều được; hình đơn giản (hộp + ruy băng + nơ); khăn vẫn lộ rõ; xanh lá tách màu với lửa và khăn đỏ trắng | Nơ trên nắp bị thân che (phải dời nơ ra mặt trước / góc hộp, hoặc làm hộp to hơn); cần cách biến mất mới thay cho "vỡ thành tàn lửa" (vd. nổ "poof" ra giấy màu / ruy băng) | ~1 lượt code + 1 lượt góp ý |
| Kẹo gậy (Candy Cane) | Vừa | Rất "Noel", kiểu cưỡi chổi phù thủy dễ thương | Thanh mảnh nên ngồi trông chênh vênh, hai "tay" lửa thõng xuống dưới thanh; **sọc đỏ trắng trùng màu khăn**, hai thứ sọc đỏ trắng chạm nhau nhìn rối; móc kẹo ở một đầu nên có hướng (bay ngược chiều thì lạ, có thể phải lật) | ~1 lượt + 1-2 lượt góp ý |
| Xe trượt tuyết | Khó nhất | Biểu tượng Noel rõ nhất | Pet phải ngồi **trong** xe → thành xe che phần dưới thân, **che mất khăn** (trái với ý 4) trừ khi cho pet ngồi cao hẳn lên (trông như đứng); "tay" lửa của shader không thả qua thành xe được (phải vẽ tay riêng); xe có đầu có đuôi → bay ngược chiều phải lật xe; hình phức tạp (thân cong, càng trượt, hoa văn), cần thêm chỗ trên khung vẽ; xe không có tuần lộc trông hơi trống | ~2-3 lượt + góp ý |

- **Claude đề xuất: hộp quà.** Chỉ thay khi bật Xmas outfit; Normal outfit vẫn là khúc gỗ.
- **Còn mở (chờ user):** chọn vật nào; nếu hộp quà: màu (xanh lá + ruy băng đỏ như ảnh thử, hay màu khác), nơ đặt ở đâu, biến mất kiểu gì (nổ ra giấy màu / bị lửa bén cháy thành tàn như khúc gỗ / nắp bật ra rồi biến mất).
- **User chốt:** **vẫn dùng khúc gỗ** khi bay ở Xmas outfit (không dùng hộp quà / kẹo gậy / xe trượt tuyết), nhưng khúc gỗ **có thêm đốm tuyết** (mảng tuyết trắng đọng trên khúc gỗ, chỉ khi bật Xmas outfit; Normal outfit giữ khúc gỗ như cũ). Khăn vẫn phải thấy khi bay.

### Lượt 41 (2026-11-15) — code bước 1-2 của trang phục Giáng sinh: gỡ mũ, khăn len ở `normal` (CHỜ DUYỆT)
- **Đã làm (theo thứ tự lượt 39):**
  1. **Gỡ mũ Noel:** revert commit mũ lượt 38 (`SantaHatProp`, `set_santa_hat`, `HAT_FLAME_DIP`, test mũ, nút preview).
  2. **Khăn len** (`src/overlay/outfits.py` `ScarfProp`): đỏ sọc trắng đúng màu bản thử lượt 39; ôm sát thân ở mọi khung hình (`flame_common.body_half_width` = bản CPU của thân lửa trong shader); thân lửa hơi thắt lại dưới khăn (shader nhận `uScarf`, chỉ khi quàng khăn); **mặt nhích lên 0,2 R** và miệng luôn ở trên mép khăn. Bật bằng `FlameCharacter.set_outfit("xmas")` / `"normal"` (khăn hiện / mờ dần trong 0,35 s, có vòng "poof"); `character_preview.py` có nút **Outfit normal / xmas**. App chưa bật khăn (mục Settings là bước 6).
- **Claude tự thiết kế phần còn mở của lượt 39 (để user duyệt):** nút thắt **không còn là hình hộp**: một cục vải tròn, phình ở trên, thắt nhỏ ở dưới, hơi nghiêng, có một sọc trắng chạy vòng như sọc của khăn; nút thắt nằm **gần mép thân bên phải của pet** (bên trái màn hình). **Hai đuôi ngắn chĩa sang bên** (xòe hình chữ V, một đuôi gần nằm ngang, một đuôi chéo xuống), thò ra ngoài thân nên nhìn rõ ở cỡ thật, không giống chân; mỗi đuôi có 2 sọc trắng và tua ở đầu. **Đuôi đung đưa mạnh hơn bản thử:** đi sang phải thì đuôi bị gió hất ngang ra sau, đi sang trái thì đuôi rủ xuống; mỗi lần nhún khi đi đuôi nảy theo; lúc di chuyển đuôi phất phơ thêm.
- **Chi phí:** thân khăn và nút thắt vẽ sẵn thành ảnh (chỉ vẽ lại khi cỡ thân đổi), chỉ hai đuôi vẽ mỗi khung: thêm ~0,4-0,8 ms/khung ở scale 0.75 (cả khung ~2,4 ms), trong ngân sách. Outfit `normal` vẽ y hệt trước (64/64 khung giống hệt).
- **Ảnh để duyệt** (git-ignored): `docs/references/_xmas4_scarf_zoom.png` (phóng to, có/không khăn), `_xmas4_scarf_real_size.png` (cỡ thật, nền tối/sáng), `_xmas4_scarf_walk.png` (đi phải / dừng / đi trái), `_xmas4_scarf_moods.png` (các biểu cảm khác, **chưa chỉnh**: `scared` đang bị bóp miệng, sẽ sửa ở bước 3 bằng cách cho thân dài ra).
- **Chờ user:** duyệt khăn ở `normal` (màu, độ dày, vị trí nút thắt, độ dài/hướng đuôi, độ đung đưa). Sau đó mới làm bước 3 (khăn ở mọi biểu cảm, `scared` dài người, `remind`, `fly`).

### Lượt 42 (2026-11-15) — quàng khăn thì thân dài ra (miệng giữ nguyên cỡ); viền mắt, viền miệng mảnh hơn
- **User:** khi quàng khăn nên cho thân dài ra để miệng không bị thu nhỏ, nhất là `surprised` và `scared`; viền mắt và viền miệng bớt đậm, vì viền miệng lúc cười / ngạc nhiên thì mảnh mà lúc bình thường lại to.
- **Đã làm:**
  1. **Thân tự dài ra theo cỡ miệng** (áp dụng cho **mọi** biểu cảm có miệng to, không chỉ `scared`): mỗi khung mặt đo xem miệng có lấn xuống mép khăn không; nếu lấn, thân lửa cao dần lên (lò xo, ~0,3-0,4 s) tới khi miệng vừa, giữ khe 0,03 R; hết biểu cảm thì thân thu lại. Khăn vẫn ở nguyên chỗ (phần dài thêm nằm phía trên khăn). Biểu cảm miệng nhỏ (`normal`, ngủ) không đổi. Lúc mới mở miệng, miệng có thể nhỏ trong khoảng 0,2 s trước khi thân kịp dài ra. Tối đa cao thêm 0,45 lần (`SCARF_MAX_TALLER`).
  2. **Viền mặt mảnh hơn** (cả Normal outfit lẫn Xmas): viền mắt 0,07 → 0,056 R, đường mắt nhắm 0,065 → 0,052 R, viền miệng 0,062 → 0,048 R; mặt copy từ ảnh mẫu (fig 1, fig 7) mảnh theo cùng tỉ lệ. **Viền miệng giờ dày như nhau ở mọi cỡ miệng** (trước đây miệng mở to bị thu nhỏ cho vừa mặt nên viền mảnh theo). Đường mí kiểu lông mày của `angry` giữ nguyên.
- **Ảnh** (git-ignored): `docs/references/_xmas5_before.png` / `_xmas5_after.png` (các biểu cảm, hàng trên Normal, hàng dưới Xmas), `_xmas5_ink_compare.png` (viền cũ / mới, phóng to), `_xmas5_scared_timeline.png` (scared / surprised theo thời gian, thân dài ra rồi thu lại).
- **Chờ user:** duyệt; vẫn còn chờ duyệt khăn ở lượt 41 trước khi làm tiếp bước 3 (`remind`, khúc gỗ...).

### Lượt 43 (2026-11-15) — khăn ở mọi biểu cảm (bước 3) + khúc gỗ phủ tuyết (bước 3b)
- **User:** hài lòng hoàn toàn với lượt 42 (thân dài ra, viền mảnh); bảo làm tiếp.
- **Bước 3 — khăn ở mọi biểu cảm:** đã render cả 18 biểu cảm khi quàng khăn (`docs/references/_xmas6_all_moods.png`): khăn đeo đúng chỗ ở tất cả, kể cả `remind` (đồng hồ báo thức vẫn ở bên cạnh), `chill` (chảo trên đầu), `cool`, ngủ, và khi bay trên khúc gỗ (khăn vẫn thấy rõ). `scared` / `surprised` dài người đã xong ở lượt 42. Không cần sửa thêm code.
- **Bước 3b — khúc gỗ phủ tuyết** (chỉ khi bật Xmas outfit): `LogProp` có thêm `snow` (0..1, hiện / tắt cùng lúc với khăn). Vẽ 3 mảng tuyết trắng có viền mực mảnh: một đống ở đầu trái, một đống ở đầu phải phủ lên cả mặt cắt có vân, một mảng giữa rủ xuống mặt trước giữa hai "tay" lửa. Mép dưới mảng tuyết có giọt tuyết tròn chảy xuống, viền xanh nhạt ở chân cho có khối, thêm vài chấm tuyết nhỏ trên vỏ cây. Vì pet ngồi che gần hết mặt trên khúc gỗ, tuyết chủ yếu thấy ở hai đầu và chỗ rủ xuống phía trước; đầu trái bị đuôi khăn che bớt. Normal outfit giữ khúc gỗ như cũ (kiểm tra 64 khung hình giống hệt trước).
- **Ảnh** (git-ignored): `_xmas6_snowy_log.png` (Normal / Xmas phóng to 3 lần, và cỡ thật), `_xmas6_snowy_log_real_size.png` (cỡ thật trên nền tối / sáng, cột giữa là lúc đang bay sang phải).
- **Chờ user:** duyệt khúc gỗ phủ tuyết, rồi mới làm bước 4 (tuyết rơi).

### Lượt 44 (2026-11-15) — tuyết trên khúc gỗ dày hơn
- **User:** làm tuyết dày hơn cho dễ nhìn.
- **Đã làm:** đống tuyết hai đầu cao gần gấp đôi (0,13-0,14 → 0,24-0,25 R) và rộng hơn, rủ xuống mặt trước sâu hơn (đầu trái 0,22 R, đầu phải 0,17 R, mảng giữa 0,28 R), giọt tuyết dài hơn, chấm tuyết trên vỏ cây to hơn và nhiều hơn (3 → 5). Ở cỡ thật giờ thấy rõ tuyết ở cả hai đầu lẫn giữa hai "tay" lửa.
- **Ảnh** (git-ignored): `docs/references/_xmas7_thicker_snow.png`, `_xmas7_thicker_snow_real_size.png`.
- **Chờ user:** duyệt, rồi làm bước 4 (tuyết rơi).

### Lượt 45 (2026-11-15) — bước 4: tuyết rơi (chỉ khi bật Xmas outfit)
- **User:** duyệt tuyết dày trên khúc gỗ (lượt 44), bảo làm tiếp bước 4. **Claude hỏi** tuyết rơi ở đâu: **user chọn "chỉ quanh pet"** (trong cửa sổ nhỏ của pet, không làm lớp phủ cả màn hình).
- **Đã làm:** `src/overlay/outfits.py` `SnowFall`, bật / tắt cùng Xmas outfit.
  - Khoảng 7 bông tuyết mỗi giây ở cỡ mặc định, rơi chậm, đung đưa nhẹ. 30% là tinh thể sáu cánh, còn lại là chấm tròn; bông to rơi nhanh hơn (trông gần hơn). Tuyết dày dần lên trong 1,5 s sau khi bật outfit.
  - Tuyết nằm yên theo màn hình (giống tia lửa): pet đi thì đi xuyên qua tuyết. Khi pet đi sang một bên, tuyết được thêm vào từ phía đó để phía trước không bị trống.
  - **Chạm lửa thì tan "xèo":** một làn hơi nước nhỏ bay lên và một tia lửa vàng tí xíu bật lên rồi tắt. Code so vị trí bông tuyết với đường viền trên của ngọn lửa trong từng khung hình (`FlameRenderer.top_edge`, mới).
  - Rơi tới khúc gỗ (khi bay) hoặc tới mặt đất dưới chân pet thì nằm lại một chút rồi mờ đi.
  - Gần mép cửa sổ thì bông tuyết mờ dần, nên không thấy khung cửa sổ.
  - Bông tuyết trắng có quầng xanh nhạt mềm để vẫn thấy trên nền trắng.
  - Tắt outfit thì ngừng tuyết mới, tuyết đang rơi rơi nốt.
  - Tốn thêm khoảng 0,3 ms mỗi khung hình (bông tuyết vẽ sẵn thành ảnh nhỏ). Normal outfit vẽ y như cũ (64 khung hình giống hệt).
- **Ảnh** (git-ignored): `docs/references/_xmas8_snowfall.png` (đứng yên / đang đi sang phải / trên khúc gỗ / scared; hàng trên nền tối, giữa nền sáng, dưới cùng là cỡ thật), `_xmas8_snowfall_zoom.png` (phóng to).
- **Chờ user:** duyệt tuyết rơi; tiếp theo là bước 5 (biểu cảm chúc mừng + câu chúc Giáng sinh).

### Lượt 46 (2026-11-15) — BỎ tuyết rơi; bước 5: biểu cảm chúc mừng + câu chúc Giáng sinh
- **User:** tuyết rơi không cần thiết lắm, **bỏ đi**; làm bước 5 (biểu cảm chúc mừng).
- **Đã làm:** gỡ toàn bộ code tuyết rơi của lượt 45 (`SnowFall`, `FlameRenderer.top_edge`, test) bằng một commit revert. **Tuyết đọng trên khúc gỗ (lượt 43-44) vẫn giữ.** Bước 4 trong thứ tự ở lượt 39 coi như hủy.
- **Bước 5 — Claude hỏi, user chốt:** (1) câu chúc Giáng sinh **chỉ có khi bật Xmas outfit**; (2) hiện **khi click trái** (một phản ứng ngẫu nhiên trong nhóm) **và lúc rảnh** (thỉnh thoảng thay câu tự nói); không chúc ngay khi bật outfit / mở app.
- **Đã làm (bước 5):**
  - **Biểu cảm `cheer`** (dùng chung cho mọi dịp, sau này sinh nhật / Tết chỉ đổi chữ): mắt nhắm cười "^ ^", miệng cười há to hình chữ D, đầu nghiêng nhẹ, lửa cao và sôi nổi, nhún lấy đà rồi nhảy lên một cái kèm một chùm tia lửa. Kéo dài 3 s.
  - **Bong bóng chúc mừng** to và đẹp hơn bong bóng thường: thẻ màu kem viền đỏ dày, bo góc; dòng tiêu đề chữ đậm 22px màu đỏ, có 🎄 hai bên (không bao giờ xuống dòng); dưới là một câu chúc chữ xanh lá 14px, căn giữa, tự xuống dòng thành thẻ gọn (rộng tối đa 290px). Tự ẩn sau thời gian đọc + 1,5 s.
  - **Câu chúc** ở `data/greetings.json`, mỗi ngôn ngữ 6 câu (tiêu đề "Merry Christmas!", "Happy Holidays!", "Season's Greetings!" / "Giáng sinh vui vẻ!", "Giáng sinh an lành!", "Merry Christmas!" + một câu chúc ấm áp). Câu nào cũng ra một lần rồi mới lặp lại, không bao giờ trùng câu vừa nói. Theo Settings > Language.
  - Click trái: phản ứng `greet` vào nhóm ngẫu nhiên (ngang hàng với cười, đeo kính...), **bị loại khi không mặc Xmas outfit**. Lúc rảnh: mỗi lần tới giờ pet tự nói, có 30% (`ambient.greeting_share` trong `config.yaml`) là câu chúc thay cho câu thường. Dịp lễ lấy từ outfit (`FlameCharacter.occasion`: Xmas outfit → `xmas`).
  - Preview có nút **Cheer (greeting)** (chỉ biểu cảm, preview không có bong bóng).
  - **Lưu ý:** app chưa có chỗ bật Xmas outfit cho tới bước 6 (Settings > Outfit), nên trong app thật hiện chưa thấy câu chúc.
- **Ảnh** (git-ignored): `docs/references/_xmas9_greeting.png` (biểu cảm `cheer` + bong bóng chúc, 2 câu EN và 2 câu VI, nền tối / sáng).
- **Chờ user:** duyệt biểu cảm + bong bóng chúc; tiếp theo là bước 6 (Settings > Outfit).

### Lượt 47 (2026-11-15) — sửa bước 5 (mắt, bong bóng chúc) + bước 6: Settings > Outfit (ĐÃ CODE)
- **User góp ý bước 5:** mắt của biểu cảm `cheer` cách miệng xa thêm một chút; viền bong bóng câu chúc bo tròn cho đẹp; bong bóng phải thẳng chính giữa với pet; làm tiếp các bước còn lại.
- **Đã làm:**
  1. **Mắt xa miệng hơn (`cheer`):** mắt nhích lên 0,08 R và khoảng cách mắt - miệng tăng thêm 0,1 R (trường mới `mouth_gap` của `Expression`, mặc định 0 nên các biểu cảm khác không đổi). Khi quàng khăn, thân vẫn tự dài ra cho miệng vừa như lượt 42.
  2. **Bong bóng bo tròn đẹp:** trước đây góc bo tròn nhưng **lộ ra 4 góc vuông màu trắng** (nền cửa sổ) phía ngoài viền, nhìn như thẻ vuông. Giờ cửa sổ bong bóng trong suốt và tấm thẻ được tự vẽ (bo tròn, khử răng cưa), nên ngoài viền là nền desktop. Bong bóng chúc bo tròn hơn (bán kính 14 → 22 px), rộng rãi hơn chút (lề 12/20 px, rộng tối đa 310 px). Bong bóng câu thường / nhắc việc cũng hết góc trắng (hình dáng giữ nguyên).
  3. **Thẳng giữa pet:** trong app, bong bóng vốn đã căn giữa theo tâm pet; ảnh duyệt lượt 46 bị lệch trái là **do script vẽ ảnh** (tính sai tỉ lệ màn hình 125%), không phải lỗi app. Ảnh mới vẽ đúng như app đặt (có đường kẻ xanh ở tâm pet để kiểm tra; E2E: tâm bong bóng 768,5 / tâm pet 768). Thêm: bong bóng chúc **đặt cao hơn 0,7 R** để không che mấy lưỡi lửa trên đỉnh đầu (thẻ chúc to và đặc; bong bóng thường giữ nguyên vị trí cũ).
  4. **Bước 6 — Settings > Outfit:** mục **Outfit** trong Settings, hai nút `Normal outfit` / `Xmas outfit` (ghi chú: "Xmas: a knitted scarf, snow on the log and, now and then, a Christmas greeting."). Chọn là đổi ngay (khăn hiện / mờ dần kèm "poof"), được nhớ trong `settings.json` (mặc định `character.outfit: normal` trong `config.yaml`), mở lại app vẫn giữ. Chỉ chọn tay, không tự đổi theo ngày (lượt 40). Từ giờ trong app thật đã thấy khăn, khúc gỗ phủ tuyết và câu chúc Giáng sinh.
- **E2E** (chạy app thật, thư mục dữ liệu riêng, không đụng pet đang chạy): mở Settings → bấm Xmas → pet đổi outfit, `settings.json` = `{"outfit": "xmas"}`; click ra phản ứng chúc → bong bóng chúc hiện, căn giữa, cao hơn 0,7 R; mở lại app → vẫn Xmas; về Normal → không còn câu chúc.
- **Ảnh** (git-ignored): `docs/references/_xmas10_cheer_eyes.png` (khoảng cách mắt - miệng: cũ / thử / đã chọn `eye_y -0.08, gap 0.10` là cột thứ 3), `_xmas10_greeting_zoom.png` (phóng to, góc bo tròn + tâm pet), `_xmas10_greeting_real_size.png` (cỡ thật), `_xmas10_settings_outfit.png` (Settings).
- **Phát hiện thêm (chưa sửa, chờ user):** ở các biểu cảm lửa cao (`cheer`, `scared`, `angry`...), lúc lửa bùng lên đỉnh lửa đôi khi bị **cắt bằng** vì chạm trần vùng vẽ của shader (4,4 R trên chân). Có thể nâng trần vùng vẽ (cửa sổ pet còn chỗ tới ~4,65 R).
- **Chờ user:** thử trên desktop thật (cần khởi động lại pet), duyệt; trang phục Giáng sinh (H5) coi như xong nếu user ưng.

### Lượt 48 (2026-11-15) — sửa đỉnh lửa bị cắt bằng (ĐÃ CODE)
- **User:** "ok sửa đi" (lỗi phát hiện ở lượt 47).
- **Tái hiện:** đo 360 khung hình mỗi biểu cảm: lửa của `surprised`, `angry`, `alert`, `cheer`, `yuck` muốn bùng cao tới ~4,9 R, nhưng shader làm lửa nhỏ dần từ 4,0 R và tắt hẳn ở 4,4 R, nên **30-66% số khung hình** của các biểu cảm này có đỉnh lửa bị ép thành mặt bằng (biểu cảm thường ~3%).
- **Đã sửa:** trần vùng vẽ lửa của shader 4,4 → **5,2 R** (lửa chỉ nhỏ dần từ 4,8 R: giờ dưới 1,5% khung hình chạm tới, mà chỉ chạm nhẹ); **cửa sổ pet cao thêm** (236 → 260 × scale, ở scale 0.75 là 177 → 195 px; khoảng trên chân 4,65 → 5,17 R) để đỉnh lửa cao hơn vẫn nằm gọn trong cửa sổ (đo: không khung nào chạm mép trên). Mọi thứ đặt theo vị trí chân pet nên di chuyển, icon khay, bong bóng không đổi. Tốn thêm ~0,1 ms mỗi khung hình.
- **Ảnh** (git-ignored): `docs/references/_xmas11_flame_top.png` (trước / sau, cùng các khung hình).
- **Chờ user:** thử trên desktop thật cùng lượt 47.

### Lượt 49 (2026-11-27) — dán ảnh (`Ctrl+V`) và tải file lên trong khung chat; tạo `GEMINI.md`
- **User:** tạo `GEMINI.md` giống hệt `CLAUDE.md`, thêm tính năng dán (`Ctrl+V`) ảnh hoặc tải lên file trong đoạn chat, rồi phát hành version mới trên GitHub theo quy tắc đặt tên version (thêm feature mới → `v0.3.0`).
- **User chốt thiết kế:**
  1. Dán ảnh hoặc chọn file sẽ **đính kèm vào hàng xem trước** phía trên ô nhập (có nút `×` xóa) để gõ thêm câu hỏi rồi bấm Gửi (hoặc bấm Gửi luôn không cần gõ chữ; khi không gõ chữ thì pet dùng câu nhắc mặc định theo ngôn ngữ Settings).
  2. Định dạng hỗ trợ: **ảnh** (`.png`, `.jpg`, `.jpeg`, `.webp`, `.gif`, `.bmp` — `.bmp` chuyển sang PNG), **PDF** (`.pdf`), và **file văn bản / code** (`.txt`, `.md`, `.csv`, `.json`, `.yaml`, `.py`, ...), tối đa **5 tệp/lượt** và **10 MB/tệp** (`chat.max_attachments`, `chat.max_attachment_mb` trong `config.yaml`).
  3. Phát hành thẳng bản chính thức **`v0.3.0`**.
- **Đã làm:** `src/chat/attachments.py` (đọc clipboard `QImage` / URL file nội bộ / chọn file, kiểm tra dung lượng & định dạng, tạo payload khối đa phương tiện chuẩn LangChain cho cả Gemini và OpenAI), `ChatInput` + thanh xem trước + nút `📎` + hiển thị thumbnail/nhãn tệp trong `src/chat/chat_bubble.py`, `SessionMemory` / `run_agent` / `AgentWorker` nhận nội dung đa phương tiện, `agent/errors.py` thêm lỗi `BAD_INPUT` (EN/VI).

### Lượt 50 (2026-11-28) — Thêm bộ cài đặt Windows `Lavenzure-Setup.exe` (F4b)
- **User:** đồng ý phát hành dạng app Windows có bộ cài đặt (`Lavenzure-Setup.exe`, không cần quyền Admin), và phát hành **song song cả `Setup.exe` lẫn `.zip`** ở mỗi bản GitHub Release (để bản portable và sau này phục vụ auto-update).
- **Đã làm:**
  - `scripts/lavenzure.iss` (Inno Setup 6): cài cho user hiện tại vào `%LOCALAPPDATA%\Programs\Lavenzure` (`PrivilegesRequired=lowest`), shortcut Start Menu, tùy chọn icon Desktop, `CloseApplications=yes` khi nâng cấp/gỡ, dọn khóa autostart `HKCU\...\Run\Lavenzure` khi gỡ (`uninsdeletevalue`), giữ nguyên dữ liệu người dùng ở `%LOCALAPPDATA%\Lavenzure`.
  - `scripts/build.py`: thêm bước tìm `ISCC.exe` và build `dist/Lavenzure-Setup-<ver>-win-x64.exe` + `.sha256` bên cạnh `.zip` (flag `--require-installer` dùng trong CI).
  - `.github/workflows/release.yml`: build với `--require-installer`, đính kèm cả `Setup.exe`, `.zip` và các file `.sha256` lên GitHub Release.
  - Cập nhật `README.md`, `README_vi.md`, `docs/implementation_plan.md`.

### Lượt 51 (2026-11-28) — Tự kiểm tra & cập nhật từ GitHub Releases (P7)
- **User:** đồng ý làm ngay tính năng tự kiểm tra & cập nhật bản mới khi mở app, kiểm tra ổn rồi phát hành bản mới.
- **Đã làm:**
  - `src/updater.py`: kiểm tra `releases/latest` trên GitHub API trong `QThread`, so sánh SemVer (kể cả `-rc.N` và `.devN`), tải gói `Setup.exe` (nếu có `unins000.exe` cạnh `Lavenzure.exe`) hoặc `.zip` (bản portable), kiểm tra `.sha256` trước khi cài, và chạy script `.cmd` tách rời để chờ app thoát, cài đè im lặng rồi tự mở lại `Lavenzure.exe`.
  - `src/main.py`, `src/ui/settings_window.py`, `src/pet_lines.py`, `config.yaml`: tự kiểm tra sau khi mở app 5 giây (pet báo khi có bản mới theo ngôn ngữ EN/VI), thêm mục `Check for updates` / `Update to v...` trong menu khay và nút/trạng thái cập nhật ở chân cửa sổ Settings.
  - `tests/test_updater.py`, `tests/test_settings_window.py`: thêm test cho so sánh phiên bản, phát hiện bản cài đặt/portable, kiểm tra SHA-256, sinh script `.cmd` và nút cập nhật trong Settings.

## Còn bàn

- **Đóng gói v0.1.0** (lượt 34-37): đã code, user thử `rc.1` trên desktop thật (chạy được) và v0.1.0 đã phát hành. Còn: user xem lại giấy phép MIT và chuyện `README.txt` trong zip.
- **Cập nhật tự động** (lượt 34, 51): đã làm ở lượt 51 (`src/updater.py`, Settings, menu khay, tự kiểm tra khi mở app). Còn thử bản cài đặt nâng cấp thật giữa hai bản release trên Windows.
- Đo lại 60 phút ở 30 fps + lửa nhẹ (`src/perf_check.py`, cần thoát pet đang chạy).
- Cách 3 (tạm dừng khi có app toàn màn hình) và cách 5 (lửa 30 khung/giây) — user để lại, chưa làm.
- Lượt 24: user thử các tính năng mới trên desktop thật và góp ý; T1, T6, P2 vẫn pending; âm thanh và hướng agent để sau.
- Lượt 39-41: trang phục Giáng sinh = khăn len (bỏ mũ lượt 38), code theo thứ tự ở lượt 39, duyệt từng bước. Lượt 40: khi bay vẫn là khúc gỗ, ở Xmas outfit có thêm đốm tuyết. Lượt 41: đã gỡ mũ + làm khăn ở `normal`. Lượt 42: quàng khăn thì thân dài ra cho miệng to vừa (mọi biểu cảm), viền mặt mảnh hơn (user duyệt). Lượt 43: khăn ở mọi biểu cảm xong, khúc gỗ phủ tuyết; lượt 44: tuyết dày hơn (user duyệt). Lượt 45: tuyết rơi quanh pet; lượt 46: user **bỏ tuyết rơi** (đã gỡ code); đã làm bước 5 (biểu cảm `cheer` + bong bóng chúc 🎄, chỉ khi bật Xmas outfit). Lượt 47: sửa mắt / bong bóng theo góp ý và làm bước 6 (Settings > Outfit); **chờ user thử trên desktop thật**. Lượt 48: đã sửa đỉnh lửa bị cắt bằng ở biểu cảm lửa cao.
