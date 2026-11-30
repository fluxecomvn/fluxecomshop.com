# Chặng 11: một khuôn đẻ ra trang "Bàn chải cho bé X tuổi" (2–6). Mỗi tuổi có dữ liệu riêng thật.
KIDS_URL = 'https://shop.tiktok.com/vn/pdp/1737541442471757697'

AGES = {
2: dict(
  teeth='16–20 răng sữa. Răng hàm sữa thứ hai thường mọc trong khoảng 20–33 tháng, nên nhiều bé 2 tuổi vẫn đang mọc nốt răng cuối',
  paste='Lượng bằng hạt gạo (vệt mỏng)', who='Bố mẹ chải toàn bộ', dentist='Khám định kỳ 6 tháng/lần (nếu chưa khám lần nào thì nên khám ngay)',
  answer='Bé 2 tuổi nên dùng bàn chải đầu nhỏ, lông mềm, cán to dễ cầm, kèm kem đánh răng có fluor lượng bằng hạt gạo. Ở tuổi này bố mẹ là người chải chính, ngày 2 lần, mỗi lần khoảng 2 phút. Bé cầm bàn chải chủ yếu để tập làm quen.',
  stage='Ở tuổi lên 2, miệng bé đã có gần đủ răng sữa nhưng răng hàm trong cùng vẫn đang nhú lên. Lợi chỗ răng sắp mọc thường sưng và nhạy cảm, nên bé hay quấy khi chải vào vùng trong cùng. Đây cũng là tuổi bé chưa biết nhổ, hay nuốt kem, nên lượng kem là điều bố mẹ cần để ý nhất.',
  brush=['Đầu chải nhỏ, vừa phủ 2–3 răng, để vào được tới răng hàm trong cùng.', 'Lông mềm, đầu lông bo tròn. Lợi chỗ răng đang mọc rất dễ đau.', 'Cán to, ngắn, có chỗ bám để bé tập cầm mà không tuột tay.', 'Không cần bàn chải điện. Tiếng rung dễ làm bé 2 tuổi sợ.'],
  how=['Cho bé ngồi trong lòng, lưng tựa vào người bố mẹ, đầu hơi ngửa. Hoặc cho bé nằm gối đầu lên đùi bạn để nhìn rõ hàm trên.', 'Lấy kem bằng hạt gạo, quẹt mỏng lên lông bàn chải.', 'Chải từng nhóm 2–3 răng theo vòng tròn nhỏ, chú ý viền lợi và mặt nhai răng hàm.', 'Cho bé tập nhổ bọt ra. Bé chưa nhổ được thì lau bọt bằng khăn mềm, không cần súc nước nhiều.'],
  issues=[('Bé mím chặt miệng, không cho chải', 'Biến giờ chải răng thành trò chơi: hát một bài khoảng 2 phút, cho bé chải răng cho gấu bông trước. Chải lúc bé chưa quá buồn ngủ.'),
          ('Bé cắn bàn chải', 'Đây là phản xạ khi lợi ngứa vì đang mọc răng. Dùng bàn chải lông mềm, để bé cắn một chút rồi mới chải tiếp. Thay bàn chải sớm nếu lông bị bẹp.'),
          ('Bé nuốt kem đánh răng', 'Lượng bằng hạt gạo được tính để nuốt phải vẫn an toàn. Đừng tăng lượng kem cho "sạch hơn".')],
  signs=['Có đốm trắng đục hoặc vệt nâu trên mặt răng cửa trên, thường là dấu hiệu sâu răng sớm do bú đêm.', 'Lợi sưng đỏ, chảy máu kéo dài dù đã chải nhẹ.', 'Bé hay đưa tay lên má, quấy khóc khi ăn đồ lạnh hoặc ngọt.'],
  faq=[('Bé 2 tuổi dùng kem đánh răng có fluor được không?', 'Được, theo khuyến nghị của Hiệp hội Nha khoa Hoa Kỳ (ADA), nhưng chỉ lấy lượng bằng hạt gạo. Lượng nhỏ như vậy giúp chống sâu răng mà vẫn an toàn nếu bé lỡ nuốt.'),
       ('Có nên cho bé 2 tuổi tự đánh răng không?', 'Cho bé cầm bàn chải tập làm quen, nhưng bố mẹ phải chải lại toàn bộ. Tay bé 2 tuổi chưa đủ khéo để chải sạch.'),
       ('Bé 2 tuổi bú bình ban đêm có cần đánh răng lại không?', 'Nên lau hoặc chải răng sau cữ bú cuối cùng. Sữa đọng trên răng suốt đêm là nguyên nhân hay gặp gây sâu răng sữa.')]),
3: dict(
  teeth='Đủ 20 răng sữa (10 hàm trên, 10 hàm dưới). Phần lớn trẻ mọc đủ trong khoảng 2,5–3 tuổi',
  paste='Lượng bằng hạt đậu (từ 3 tuổi)', who='Bé chải trước, bố mẹ chải lại', dentist='Khám định kỳ 6 tháng/lần',
  answer='Bé 3 tuổi nên dùng bàn chải trẻ em đầu nhỏ, lông mềm và tăng kem đánh răng có fluor lên lượng bằng hạt đậu. Bé đã muốn tự chải, nên để bé chải trước rồi bố mẹ chải lại cho sạch, ngày 2 lần, mỗi lần khoảng 2 phút.',
  stage='Tuổi lên 3 là lúc bộ răng sữa đã đủ 20 chiếc. Đây cũng là lúc bé bắt đầu đòi "con tự làm". Đây là cơ hội tốt để xây thói quen, nhưng tay bé vẫn chưa đủ khéo để chải sạch mặt trong và răng hàm. Từ 3 tuổi, lượng kem được tăng lên bằng hạt đậu, vì bé đã nhổ bọt tốt hơn.',
  brush=['Đầu chải nhỏ, thon, vào được mặt trong răng hàm.', 'Lông mềm, chia rãnh để kem đánh răng bám đều.', 'Cán dài vừa tay bố mẹ khi chải lại, có chỗ bám chống trơn cho tay bé.', 'Màu sắc bé thích. Bé tự chọn màu sẽ hào hứng chải răng hơn.'],
  how=['Bé đứng trước gương, tự chải trong khoảng 1 phút. Bố mẹ đứng phía sau để quan sát.', 'Bố mẹ chải lại 1 phút: mặt ngoài, mặt trong, mặt nhai, theo vòng tròn nhỏ.', 'Dặn bé nhổ bọt, không cần súc nhiều nước. Để lại một lớp fluor mỏng trên răng sẽ tốt hơn.', 'Khen bé ngay sau khi chải xong để bé nhớ cảm giác vui.'],
  issues=[('Bé chỉ chải răng cửa phía trước', 'Chỉ cho bé theo thứ tự cố định: "trên phải → trên trái → dưới trái → dưới phải", mỗi vùng đếm đến 10.'),
          ('Bé đòi tự chải, không cho bố mẹ chải lại', 'Thoả thuận "con chải 1 lần, mẹ kiểm tra 1 lần". Dùng đèn pin nhỏ "soi tìm vi khuẩn" để biến lượt chải lại thành trò chơi.'),
          ('Bé ăn vặt ngọt nhiều', 'Gom đồ ngọt vào bữa chính thay vì ăn rải rác cả ngày. Số lần ăn ngọt quan trọng hơn lượng ăn.')],
  signs=['Lỗ hoặc vệt đen ở mặt nhai răng hàm, nơi thức ăn dễ mắc lại.', 'Bé kêu ê khi ăn kem, uống nước lạnh.', 'Răng bị va đập khi bé chạy nhảy, dù trông chưa có gì bất thường.'],
  faq=[('Bé 3 tuổi dùng bao nhiêu kem đánh răng?', 'Từ 3 đến 6 tuổi, ADA khuyên dùng lượng kem có fluor bằng hạt đậu. Bố mẹ nên tự lấy kem cho bé để không lấy quá tay.'),
       ('Bé 3 tuổi đã cần dùng chỉ nha khoa chưa?', 'Khi hai răng cạnh nhau đã khít, không còn khe hở, thì nên làm sạch kẽ răng mỗi ngày. Bố mẹ làm giúp bé bằng chỉ nha khoa có cán cho trẻ em.'),
       ('Bé 3 tuổi nên khám răng bao lâu một lần?', 'Thường là 6 tháng một lần, hoặc theo hẹn của nha sĩ. Các lần khám đều đặn giúp bé quen với nha sĩ từ lúc răng còn khoẻ.')]),
4: dict(
  teeth='Đủ 20 răng sữa, chưa thay răng. Hàm bắt đầu lớn dần, chuẩn bị chỗ cho răng vĩnh viễn',
  paste='Lượng bằng hạt đậu', who='Bé tự chải, bố mẹ giám sát và chải lại buổi tối', dentist='Khám định kỳ 6 tháng/lần',
  answer='Bé 4 tuổi đã tự chải được phần lớn bằng bàn chải trẻ em lông mềm, đầu nhỏ, với kem có fluor lượng bằng hạt đậu. Bố mẹ vẫn cần giám sát mỗi lần chải và chải lại kỹ buổi tối. Dùng đồng hồ cát giúp bé chải đủ 2 phút.',
  stage='Ở tuổi lên 4, bé đã khéo tay hơn, hiểu được hướng dẫn nhiều bước và thích được giao "nhiệm vụ". Bộ răng sữa vẫn còn nguyên, nhưng các răng hàm sữa nằm khít nhau hơn, nên kẽ răng hàm là nơi rất dễ bị sâu. Đây là tuổi phù hợp để dạy bé chải đủ thời gian và bắt đầu làm sạch kẽ răng.',
  brush=['Đầu chải nhỏ, lông mềm, đầu thon để chải được mặt trong.', 'Cán dài hơn một chút để bé tự với tới răng hàm.', 'Thay bàn chải sau 2–3 tháng, hoặc ngay khi lông bị loe vì bé cắn.', 'Có thể chuẩn bị 2 bàn chải khác màu: một cho buổi sáng, một cho buổi tối, để bé thấy vui.'],
  how=['Đặt đồng hồ cát 2 phút hoặc mở một bài hát dài khoảng 2 phút.', 'Bé tự chải theo thứ tự 4 vùng. Bố mẹ nhắc vùng nào bé hay bỏ sót.', 'Buổi tối, bố mẹ chải lại toàn bộ và làm sạch các kẽ răng hàm đã khít.', 'Cho bé tự kiểm tra bằng lưỡi: "răng còn nhám không?". Răng sạch sẽ có cảm giác trơn láng.'],
  issues=[('Bé chải qua loa cho xong', 'Dùng bảng dán sao: mỗi lần chải đủ 2 phút được 1 sao, đủ 7 sao được chọn truyện tối.'),
          ('Bé bị hôi miệng buổi sáng', 'Thường do mảng bám ở mặt lưỡi và kẽ răng. Chải nhẹ mặt lưỡi và làm sạch kẽ răng buổi tối.'),
          ('Bé mút ngón tay hoặc ngậm ti giả', 'Thói quen này nếu kéo dài qua 4 tuổi có thể ảnh hưởng khớp cắn. Nên trao đổi với nha sĩ về cách cai.')],
  signs=['Thức ăn hay mắc ở một kẽ răng hàm và bé kêu đau khi nhai.', 'Răng cửa trên và dưới không khớp, hở khi bé cắn lại.', 'Có vết ố vàng nâu bám quanh cổ răng, chải không hết.'],
  faq=[('Bé 4 tuổi tự đánh răng được chưa?', 'Bé tự chải được phần lớn, nhưng chưa sạch đều mọi mặt răng. Bố mẹ vẫn nên giám sát và chải lại ít nhất 1 lần mỗi ngày, thường là buổi tối.'),
       ('Có nên dùng bàn chải điện cho bé 4 tuổi?', 'Không bắt buộc. Bàn chải tay lông mềm, chải đúng cách và đủ 2 phút là đủ sạch. Nếu dùng bàn chải điện, chọn loại cho trẻ em và vẫn cần bố mẹ giám sát.'),
       ('Bé 4 tuổi bị sâu răng sữa có cần đưa đi nha sĩ không?', 'Có. Răng sữa giữ chỗ cho răng vĩnh viễn và giúp bé nhai, nói. Sâu răng sữa để lâu không xử lý có thể gây đau, nhiễm trùng và ảnh hưởng răng mọc sau.')]),
5: dict(
  teeth='Vẫn 20 răng sữa. Nhiều bé bắt đầu có khe thưa giữa các răng cửa, đó là dấu hiệu hàm đang lớn để chuẩn bị chỗ cho răng vĩnh viễn',
  paste='Lượng bằng hạt đậu', who='Bé tự chải, bố mẹ kiểm tra lại', dentist='Khám định kỳ 6 tháng/lần, hỏi nha sĩ về trám bít hố rãnh',
  answer='Bé 5 tuổi tự chải được bằng bàn chải trẻ em lông mềm, với kem có fluor lượng bằng hạt đậu, ngày 2 lần. Bố mẹ nên kiểm tra lại sau mỗi lần chải. Răng cửa thưa ra ở tuổi này là bình thường, vì hàm đang lớn để chuẩn bị thay răng.',
  stage='Tuổi lên 5 là giai đoạn "trước giờ thay răng". Hàm bé lớn lên nên các răng cửa sữa thưa ra, nhiều bố mẹ lo lắng nhưng đây là điều tốt. Bé đã tự chải khá thành thạo, nhưng thói quen ăn vặt ở trường và việc chải vội buổi sáng khiến răng hàm vẫn dễ sâu. Đây cũng là lúc nên chuẩn bị cho bé tâm lý trước khi răng bắt đầu lung lay.',
  brush=['Đầu chải nhỏ, lông mềm. Bàn chải cho nhóm 2–6 tuổi vẫn còn phù hợp.', 'Cán dài để bé tự với tới răng hàm trong cùng.', 'Thay bàn chải đúng 2–3 tháng một lần. Bé 5 tuổi hay chải mạnh tay, lông loe nhanh hơn.', 'Để bé tự chọn và tự giữ bàn chải của mình để có trách nhiệm hơn.'],
  how=['Bé tự chải đủ 2 phút theo thứ tự 4 vùng, có đồng hồ hoặc bài hát.', 'Bố mẹ kiểm tra: vạch môi xem viền lợi răng cửa, soi mặt nhai răng hàm.', 'Vùng nào còn mảng bám (thường mặt trong răng hàm dưới) thì bố mẹ chải lại vùng đó.', 'Dặn bé nhổ bọt và không súc miệng nhiều ngay sau khi chải.'],
  issues=[('Bé lo sợ khi nghe "sắp thay răng"', 'Đọc truyện về chiếc răng đầu tiên, giải thích răng mới sẽ to và khoẻ hơn. Tránh doạ bé bằng chuyện nhổ răng.'),
          ('Bé chải vội buổi sáng trước giờ đi học', 'Đổi thứ tự: đánh răng ngay sau bữa sáng, trước khi thay đồ, để không bị vội.'),
          ('Bé ăn bánh kẹo ở trường', 'Cho bé mang nước lọc, dặn bé uống vài ngụm sau khi ăn ngọt. Buổi tối chải kỹ hơn.')],
  signs=['Có răng lung lay sớm không do va đập (trước 5 tuổi rưỡi).', 'Răng hàm có lỗ sâu hoặc vệt đen ở rãnh mặt nhai.', 'Bé thở bằng miệng, ngủ ngáy, hoặc răng cửa chìa ra nhiều.'],
  faq=[('Răng cửa bé 5 tuổi bị thưa có sao không?', 'Thường là bình thường. Khe thưa cho thấy hàm đang lớn để có chỗ cho răng vĩnh viễn to hơn. Nếu răng mọc lệch hoặc khớp cắn hở thì hỏi nha sĩ.'),
       ('Bé 5 tuổi đã cần thay sang bàn chải người lớn chưa?', 'Chưa. Đầu bàn chải người lớn quá to so với miệng bé. Bé vẫn nên dùng bàn chải trẻ em đầu nhỏ, lông mềm.'),
       ('Trám bít hố rãnh là gì, bé 5 tuổi có cần không?', 'Đây là phủ một lớp vật liệu mỏng lên rãnh mặt nhai răng hàm để thức ăn khó đọng lại. Thường làm cho răng hàm vĩnh viễn khi mọc (khoảng 6 tuổi). Bạn nên hỏi nha sĩ ở lần khám tới.')]),
6: dict(
  teeth='Bắt đầu thay răng: răng cửa sữa hàm dưới lung lay và rụng trước. Răng hàm vĩnh viễn đầu tiên (răng số 6) mọc phía sau răng hàm sữa, không thay chiếc nào',
  paste='Lượng bằng hạt đậu', who='Bé tự chải, bố mẹ kiểm tra răng số 6 và chỗ răng mới mọc', dentist='Khám định kỳ 6 tháng/lần, hỏi nha sĩ về trám bít hố rãnh răng số 6',
  answer='Bé 6 tuổi bắt đầu thay răng và mọc răng hàm vĩnh viễn số 6 ở trong cùng. Bé nên dùng bàn chải lông mềm, đầu nhỏ để với tới răng số 6, kèm kem có fluor lượng bằng hạt đậu. Bố mẹ kiểm tra lại vùng răng mới mọc mỗi tối.',
  stage='Tuổi lên 6 là mốc lớn: chiếc răng sữa đầu tiên lung lay và răng vĩnh viễn đầu tiên xuất hiện. Răng hàm số 6 mọc lặng lẽ phía sau, không thay chiếc nào, nên nhiều bố mẹ tưởng là răng sữa và lơ là. Thực ra đây là răng vĩnh viễn đi theo bé suốt đời, nhưng lại thường bị sâu sớm vì rãnh sâu và nằm trong cùng, khó chải.',
  brush=['Đầu chải nhỏ, thon để vào được tới răng số 6 trong cùng.', 'Lông mềm, vì lợi chỗ răng mới mọc thường sưng và dễ chảy máu.', 'Cuối giai đoạn này có thể chuyển sang bàn chải cho trẻ trên 6 tuổi, đầu lớn hơn một chút.', 'Thay bàn chải khi lông loe. Bé 6 tuổi thường chải mạnh hơn.'],
  how=['Bé tự chải đủ 2 phút. Nhắc bé đưa bàn chải vào tận trong cùng để chải răng số 6.', 'Với răng số 6 đang mọc dở, đặt bàn chải ngang từ khoé miệng vào để chải mặt nhai.', 'Chải nhẹ quanh răng sữa đang lung lay. Không cần né, nhưng đừng cố lắc cho rụng.', 'Bố mẹ soi kiểm tra mặt nhai răng số 6 và chỗ răng cửa mới nhú mỗi tối.'],
  issues=[('Bé không chịu chải chỗ răng lung lay vì sợ đau', 'Dùng bàn chải lông mềm, chải nhẹ theo vòng tròn nhỏ. Răng lung lay vẫn cần sạch để lợi bên dưới không viêm.'),
          ('Răng vĩnh viễn mọc phía sau khi răng sữa chưa rụng ("răng hai hàng")', 'Khá hay gặp ở răng cửa dưới. Nếu sau vài tuần răng sữa vẫn chưa lung lay thì đưa bé đi nha sĩ.'),
          ('Bé bỏ sót răng hàm trong cùng', 'Cho bé há to, nói "a", rồi đưa bàn chải tới "chiếc răng to mới mọc" và đếm đến 10 ở mỗi bên.')],
  signs=['Răng vĩnh viễn đã nhú lên phía sau mà răng sữa phía trước vẫn chắc.', 'Mặt nhai răng số 6 có vệt nâu đen hoặc lỗ nhỏ.', 'Lợi chỗ răng số 6 sưng đỏ, đau kéo dài, bé khó há miệng.'],
  faq=[('Răng số 6 của bé là răng sữa hay răng vĩnh viễn?', 'Là răng vĩnh viễn. Răng số 6 mọc phía sau răng hàm sữa cuối cùng khoảng 6 tuổi, không thay chiếc răng nào, nên dễ bị nhầm là răng sữa.'),
       ('Bé 6 tuổi còn dùng bàn chải cho bé 2–6 tuổi được không?', 'Được, nếu đầu chải vẫn vừa miệng và bé với tới răng số 6. Khi miệng bé lớn hơn, chuyển sang bàn chải dành cho trẻ trên 6 tuổi.'),
       ('Răng sữa lung lay có nên nhổ ở nhà?', 'Nếu răng đã rất lung lay và bé không đau, răng thường tự rụng. Răng lung lay lâu mà không rụng, hoặc răng mới đã mọc lệch, thì nên để nha sĩ xử lý.')]),
}

SRC = '''<div class="sources">
  <b>Nguồn tham khảo</b>
  <ul>
    <li><a href="https://www.ada.org/resources/ada-library/oral-health-topics/toothpastes" rel="nofollow noopener" target="_blank">Hiệp hội Nha khoa Hoa Kỳ (ADA) – Toothpastes: lượng kem cho trẻ dưới 3 tuổi và 3–6 tuổi</a></li>
    <li><a href="https://nhathuoclongchau.com.vn/bai-viet/huong-dan-cach-chon-ban-chai-danh-rang-theo-do-tuoi-cua-be-58432.html" rel="nofollow noopener" target="_blank">Nhà thuốc Long Châu – Hướng dẫn chọn bàn chải đánh răng theo độ tuổi của bé</a></li>
    <li><a href="https://hellobacsi.com/nuoi-day-con/cham-soc-be/4-cach-chon-ban-chai-danh-rang-cho-be" rel="nofollow noopener" target="_blank">Hello Bác Sĩ – 4 cách chọn bàn chải đánh răng cho bé</a></li>
  </ul>
  <p class="muted">Mốc mọc và thay răng ở mỗi trẻ có thể sớm hoặc muộn vài tháng. Bài viết mang tính tham khảo, không thay thế việc khám của nha sĩ. Giá theo bảng giá TokyoElite ngày 01/12/2026.</p>
</div>'''

def body(age, d):
    li = lambda xs: ''.join(f'<li>{x}</li>' for x in xs)
    issues = ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in d['issues'])
    prev_ = f'<a href="/bai-viet/ban-chai-cho-be-{age-1}-tuoi/">bé {age-1} tuổi</a>' if age > 2 else ''
    next_ = f'<a href="/bai-viet/ban-chai-cho-be-{age+1}-tuoi/">bé {age+1} tuổi</a>' if age < 6 else ''
    around = ' và '.join(x for x in [prev_, next_] if x)
    return f'''
<div class="answer"><p><b>Trả lời nhanh:</b> {d['answer']}</p></div>

<nav class="toc" aria-label="Mục lục"><b>Trong bài này</b><ol>
  <li><a href="#giai-doan">Răng bé {age} tuổi đang ở giai đoạn nào?</a></li>
  <li><a href="#chon">Chọn bàn chải thế nào?</a></li>
  <li><a href="#cach-chai">Ai chải và chải ra sao?</a></li>
  <li><a href="#kho-khan">Khó khăn hay gặp</a></li>
  <li><a href="#nha-si">Khi nào cần đi nha sĩ?</a></li>
  <li><a href="#hoi-dap">Hỏi đáp nhanh</a></li></ol></nav>

<h2 id="giai-doan">Răng của bé {age} tuổi đang ở giai đoạn nào?</h2>
<p>{d['stage']}</p>
<div class="table-wrap"><table>
  <thead><tr><th>Bé {age} tuổi</th><th>Cần biết</th></tr></thead>
  <tbody>
    <tr><td>Số răng</td><td>{d['teeth']}</td></tr>
    <tr><td>Kem đánh răng có fluor</td><td>{d['paste']}</td></tr>
    <tr><td>Ai chải</td><td>{d['who']}</td></tr>
    <tr><td>Số lần, thời gian</td><td>2 lần/ngày (sáng và trước khi ngủ), mỗi lần khoảng 2 phút</td></tr>
    <tr><td>Khám răng</td><td>{d['dentist']}</td></tr>
  </tbody>
</table></div>

<h2 id="chon">Bé {age} tuổi nên dùng bàn chải như thế nào?</h2>
<ul>{li(d['brush'])}</ul>

<div class="inline-cta">
  {{IMG:kids.webp|Bàn chải TokyoLife cho bé 2 đến 6 tuổi, lông mềm 0,12 mm, đầu thon}}
  <div>
    <p><b>Bàn chải TokyoLife cho bé 2–6 tuổi:</b> lông mềm mịn 0,12 mm, đầu thon gọn, cán xoắn dễ cầm. Gói bàn chải cho bé giá khuyến mãi 99.000₫ (giá gốc 169.000₫, bảng giá 01/12/2026).</p>
    <a class="btn primary" href="{KIDS_URL}" target="_blank" rel="noopener" data-cta="mid">Xem bàn chải cho bé trên TikTok Shop</a>
  </div>
</div>

<h2 id="cach-chai">Ai chải răng cho bé {age} tuổi và chải ra sao?</h2>
<ol class="steps">{li(d['how'])}</ol>

<h2 id="kho-khan">Bé {age} tuổi hay gặp khó khăn gì khi đánh răng?</h2>
{issues}

<a class="tool-promo" href="/cong-cu/thu-thach-danh-rang/" data-cta="game-promo"><span class="eyebrow">Trò chơi miễn phí</span><b>Thử thách 21 ngày đánh răng</b><span>Bảng dán sao online, đồng hồ 2 phút và giấy khen in được cho bé. Không cần đăng nhập.</span><span class="go">Chơi cùng bé →</span></a>

<h2 id="nha-si">Khi nào cần đưa bé {age} tuổi đi nha sĩ?</h2>
<p>Ngoài lịch khám định kỳ, hãy đưa bé đi khám sớm nếu bạn thấy:</p>
<ul>{li(d['signs'])}</ul>

<h2 id="hoi-dap">Hỏi đáp nhanh</h2>
{{FAQ}}

<h2>Tóm lại: bé {age} tuổi cần gì để răng khoẻ?</h2>
<p>Bàn chải đầu nhỏ, lông mềm; kem có fluor lượng <b>{d['paste'].split('(')[0].strip().lower().replace('lượng ', '')}</b>; chải 2 lần mỗi ngày, mỗi lần khoảng 2 phút; khám răng 6 tháng một lần. Xem thêm hướng dẫn cho {around}, hoặc bài <a href="/bai-viet/ban-chai-long-cung-hay-mem/">bàn chải lông cứng hay mềm</a> để hiểu vì sao trẻ em luôn nên dùng lông mềm.</p>

<div class="cta-box">
  <p><b>Bàn chải TokyoLife cho bé 2–6 tuổi</b> · lông mềm 0,12 mm · gói 99.000₫ (01/12/2026)</p>
  <a class="btn primary" href="{KIDS_URL}" target="_blank" rel="noopener" data-cta="end">Mua bàn chải cho bé trên TikTok Shop</a>
</div>
{SRC}
'''

KIDS = []
for age, d in AGES.items():
    KIDS.append({
        'slug': f'ban-chai-cho-be-{age}-tuoi', 'cat': 'cho-be',
        'title': f'Bàn chải cho bé {age} tuổi: chọn loại nào, chải thế nào?',
        'h1': f'Bàn chải cho bé {age} tuổi: chọn loại nào, chải thế nào cho đúng?',
        'desc': (f'Bé {age} tuổi nên dùng bàn chải gì, bao nhiêu kem đánh răng, ai chải và chải ra sao. ' + d['paste'].split('(')[0].strip() + ' kem, chải 2 lần/ngày, khám răng 6 tháng/lần.'),
        'lead': f'Mỗi tuổi răng bé một khác. Bài này chỉ nói về bé {age} tuổi: răng đang ở giai đoạn nào, nên chọn bàn chải ra sao, ai là người chải, những khó khăn hay gặp và dấu hiệu cần đi nha sĩ.',
        'date': '2026-11-30', 'date_vi': '30/11/2026', 'read': 5,
        'image': 'card_kids.webp', 'image_alt': f'Bàn chải TokyoLife lông mềm cho bé {age} tuổi',
        'top_cta': (f'Đang tìm bàn chải đầu nhỏ, lông mềm cho bé {age} tuổi? Bàn chải TokyoLife cho bé 2–6 tuổi có gói giá khuyến mãi 99.000₫ trên TikTok Shop (bảng giá 01/12/2026).', KIDS_URL),
        'faq': d['faq'], 'body': body(age, d),
    })
