"""
بررسی خودکار پرسش‌های پایان درس‌های مسیر پایتون

پاسخ درست هر پرسش به‌صورت هش ذخیره شده تا با نگاه کردن به این فایل لو نرود
"""

import hashlib

ANSWER_KEYS = {
    "1.1": ["2f974733f7803081", "5d1c05f5899e4d69", "e6f6f6ff3c57b32b", "a5d10c5bee157bde", "72469998c78c9b98"],
    "1.2": ["888a560c78352f2b", "edebcda27785c49e", "03b131c16af499f1", "8dcee377ef51ceaf", "a8da7f97b6e59e62"],
    "1.3": ["9bd2fb6083b37007", "1ab30552de01c791", "68ea4d3c896accdb", "956ca59fa6ddd263", "09df9ce79f3ffd99"],
    "1.4": ["3ad973e76713118a", "e8808ad45919bd1b", "7beb8ace33b0fb4e", "91081d240e342c88", "fa1091f7d98b66a0"],
    "2.1": ["5cb603478bd6ca23", "366c71db49cf207d", "22c52b8f4157fc8d", "687d3e84b2410a7f", "016d5832a7aee46f"],
    "2.2": ["0ee9b238856c4009", "5a17ba2d0c26c8fe", "ec1f216758e43e8a", "df4383e9fe2b1a56", "7f89061af226f331"],
    "2.3": ["3a1f55ad7ca2ef4c", "5d02078ee62efac3", "c717cd6e0ec91570", "88554ab959ea7b43", "734a59c20995e6b2"],
    "2.4": ["4d396ba358ad7d90", "d5339820f934cabc", "4cff5077fbc664ba", "9303d47b5540ff57", "291a66c0cb28df85"],
    "3.1": ["90120380068f60c7", "7ea0db0eca119d0c", "fa865a1f726a4193", "fe5ae6abb2cd7c85", "bd933f5ecf28af7d"],
    "3.2": ["bc5f798e1ed0cd17", "b612e572c3336f6a", "8e32cf839c49fb2d", "69fdeeb4510e24d9", "42baf7c9bcbce2df"],
    "3.3": ["644e39776c1dcc03", "d60c0da59be353f5", "d7e0a403d9a165d9", "c663c599f2a60742", "171c3f858fa36fe0"],
    "3.4": ["b55f65aa0781e091", "a4e669446ffab4a9", "5e878c4698fdee50", "1821e04ec0ce882d", "c3a67ee38944fc03"],
    "4.1": ["99054e394a998146", "6f2dde4eca11dd6c", "1649eef964c4d765", "743d4ffa47adff8c", "866ca20d280d9f4a"],
    "4.2": ["2f828a26d2f17284", "293375c36672bca8", "06788ce27440810c", "5ca0b122782353c6", "20411d36d1c0738f"],
    "4.3": ["3cb7bdf193a2f242", "f2dea52e713229b2", "2b31cacbcd457aa0", "7f1792c21e301ff9", "081e46a8b04e14bf"],
    "4.4": ["563de4421c7372b4", "14b23c38348c8577", "452d06c55c542f55", "de89b0a571fd03ea", "647ab315b5e206cc"],
    "5.1": ["adae91a7d712e982", "b119438c618a7cb6", "81794dce965e52a9", "b8ce9de2d7745e0c", "823f4d746f1b8396"],
    "5.2": ["a05680c36c308be9", "adfa214031134a84", "bbabfd9de8fa228f", "edfb36360eb6d8bf", "d14032d768191b28"],
    "5.3": ["e15ae90440f258b2", "9d3a56a11e3e78d0", "842cdbb62dc02e09", "de185417cd3f9300", "7a88cf4e723f0b83"],
    "5.4": ["d5a64eec9bc7f0ef", "dbe7611b313e5fd3", "2b68c7e33393060d", "7433953b50e40c1e", "ef759fc282a751e7"],
    "6.1": ["711ed78b2e56cf6b", "66ed9500b245dad4", "aaa7e11e5cdc6c8c", "bbfda497d59a4ba1", "40ccf598e67db350"],
    "6.2": ["1c29586ef55aea2d", "1f296795af3d16d6", "6102f37b4da20c6c", "981bef1b5a07deb1", "5aadce5b92ea9088"],
    "6.3": ["d85c7cb42c87ca23", "0d571bd046607b84", "ef3ceb85b09de3d4", "55d8f855eb20f549", "869e8091929b42be"],
    "6.4": ["8764861ec37a9dd4", "16eff830a4075e62", "8c650b70c06c8d8b", "7c6024d450cb3460", "7f40f694e11c1c2a"],
    "7.1": ["fb76220da47803b9", "013fc70180037f75", "dbd8e6617aa2ff8e", "08153d3031d59690", "1d4e20d8cb15e856"],
    "7.2": ["5e8e71e524b27b98", "7a9f44746a9da33b", "869df52471990e6b", "cbd4fe513701bc01", "12d9f2c3efcf7e00"],
    "7.3": ["4ddb109db335903c", "5204f04c6f1d425e", "b5b7094849a82dfe", "4023b6c85577234b", "05554f23f1ed6f67"],
    "7.4": ["760a5190e707c54b", "08ac8be41df9f564", "ab2dac11544390a1", "aa60c2f2cc2d5b87", "6b979937e3f03d04"],
    "8.1": ["69e23c9c470c14c0", "8f85b6c5d42c2bfb", "aa0527946c387edc", "17436787e0fd3366", "bc18af74498f9bfb"],
    "8.2": ["3c6a7dff0abc6ea7", "0af43021520138ff", "046011a07830374e", "8c3ed80d17d9066b", "e90b64e56d587a91"],
    "8.3": ["121b8704edd599a7", "0cec90ad74dd19a4", "45aea5b0646afc22", "b764694915e34ba1", "e0ed97a2f4ec82b8"],
    "8.4": ["9d50d09e865232bc", "0103895759d0d41b", "35948f8eb969b4f5", "fef897d13f3caf73", "ed4b5311d2674483"],
    "9.1": ["b63672b3f63a328a", "02eb6ab80b586b3b", "3f3e11a6d9bd85ee", "850692e5f14d4dba", "92fd41498f81ec65"],
    "9.2": ["17c619f16438e2c8", "4d0314aac560c734", "c2a03f9aa536764b", "2e9e29eb28d830c9", "b2c891dd02555207"],
    "9.3": ["5701824a9fe214f9", "912aa378b694f0db", "373bb90b70a7e4f5", "8e15eba31d060b5b", "3d878562e5f50d19"],
    "9.4": ["cfabb6dc76c55b81", "6ba2c20e05d40dc7", "b19bb4954f12d133", "49e21efb8ff48fb7", "7175ff5aa139c6a0"],
    "10.1": ["484f488dcab5c2a2", "28d7724ab47c92e2", "4da19ec23164d9a1", "f9d61e0f78dab104", "af80da4a876db136"],
    "10.2": ["04c377c8c7253f2a", "d144e38f2fb0e10f", "5a9bc190fc349185", "fbba53e587c10ea0", "5762abe2a63f0fc0"],
    "10.3": ["114d113a3019a2ef", "a3317be0e89e6918", "69cf67798b18f41c", "dac5cbd8945cf255", "3b4a3b93a90aaae6"],
    "10.4": ["d6751e011606946c", "666b01c0d108e6b5", "95d512d68876a06d", "213f96fb605cbc1c", "5e40fb5059837a4a"],
    "11.1": ["851b8631256725dc", "48fbe55abf7e6bd2", "57a55ce50b07aae8", "f0f1ee2719501d83", "01d3b8cd772245e9"],
    "11.2": ["aed4a7682e459e07", "a38c9cb3e69dcdba", "56770e6e177235ff", "d8506b6beeb59b4f", "0961319a2ff25d6a"],
    "11.3": ["27dc0c78a1ef2ee8", "0ac98bc0d73d8667", "1801072ed84d7479", "e1eda5721af3da2a", "c575531deafbb479"],
    "11.4": ["a80f004f20214d1f", "64866386bf9f4d20", "98f9db75766c5b3a", "5979e11aa0d4ae9e", "e9761a9b1a5ce2ba"],
}

_DIGITS = str.maketrans("۰۱۲۳۴۵۶۷۸۹٠١٢٣٤٥٦٧٨٩", "01234567890123456789")


def _normalize(value):
    if value is None:
        return None
    text = str(value).strip().translate(_DIGITS)
    return text if text.isdigit() else None


def _digest(lesson, number, answer):
    return hashlib.sha256(f"jozveh:{lesson}:{number}:{answer}".encode("utf-8")).hexdigest()[:16]


def check_answers(lesson, answers):
    """پاسخ‌های شما را با کلید درس مقایسه می‌کند و امتیازتان را نشان می‌دهد"""
    keys = ANSWER_KEYS[lesson]
    correct = 0
    for number, expected in enumerate(keys, start=1):
        given = _normalize(answers.get(number))
        if given is None:
            print(f"⬜ پرسش {number}: هنوز پاسخ نداده‌اید")
        elif _digest(lesson, number, given) == expected:
            correct += 1
            print(f"✅ پرسش {number}: درست")
        else:
            print(f"❌ پرسش {number}: نادرست؛ دوباره فکر کنید")
    print()
    print(f"🏁 امتیاز شما: {correct} از {len(keys)}")
