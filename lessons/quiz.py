"""
بررسی خودکار پرسش‌های پایان درس‌های مسیر Python

پاسخ درست هر پرسش به‌صورت هش ذخیره شده تا با نگاه کردن به این فایل لو نرود
"""

import hashlib

ANSWER_KEYS = {
    "1.1": [
        "f872c4a1bb4ef580",
        "ab8eb8ab7e36a759",
        "e6f6f6ff3c57b32b",
        "a5d10c5bee157bde",
        "8b8d1c3e3a6dcae1"
    ],
    "1.2": [
        "0bec092d66a62341",
        "e547414ee72a5ade",
        "850be9a95c9ce14b",
        "15de1e1c37c269df",
        "a8da7f97b6e59e62"
    ],
    "1.3": [
        "7eb3ae8d7161d3c1",
        "cff605dd85adcd4d",
        "7a3db22b877d8859",
        "5d248d04674304fd",
        "fa5ef919c9514e58"
    ],
    "1.4": [
        "897a53e65457f4d9",
        "ec4a58c5b4507e60",
        "6eb6669bb8807769",
        "8108a2101c0c4464",
        "f36708162ba5e535"
    ],
    "2.1": [
        "d37428edf304b194",
        "df5141265a0b4e9d",
        "f963300e4d97e73c",
        "ea0ec316cda59bf5",
        "e13735486dd60d02"
    ],
    "2.2": [
        "0ee9b238856c4009",
        "b9d2a86bb173c553",
        "3156d911073f0d9c",
        "17b022b4b52a0345",
        "7f89061af226f331"
    ],
    "2.3": [
        "3a1f55ad7ca2ef4c",
        "4a247c05bd601e09",
        "c717cd6e0ec91570",
        "88554ab959ea7b43",
        "b815a5a466519bcf"
    ],
    "2.4": [
        "129c32addf329c1c",
        "4999bc9785d519b3",
        "3c16f21fa3dc2146",
        "9303d47b5540ff57",
        "aefd05c2ff6e4f80"
    ],
    "3.1": [
        "62f2fcd405065110",
        "7ea0db0eca119d0c",
        "251a626b5b8255e6",
        "1a3d3ed6d461c2d9",
        "c33cf810b1bd6e7b"
    ],
    "3.2": [
        "abb4282eeee121c4",
        "2f53d3d8d45fc00d",
        "8e32cf839c49fb2d",
        "df33a206b00a2ca9",
        "f9597c10b4ed40ed"
    ],
    "3.3": [
        "e7015692dc5805f6",
        "72a81dc9cd77b5d2",
        "d7e0a403d9a165d9",
        "a19a417ba92b9a25",
        "22e4dbe1cd86d556"
    ],
    "3.4": [
        "d0bce58a3aaf4a72",
        "c5de12e80e2835f6",
        "455773171d774170",
        "a16b94681d33c1ed",
        "c3a67ee38944fc03"
    ],
    "4.1": [
        "c2a9a5a356b69ce8",
        "dd1b7048c529e53b",
        "846ff424e3100efa",
        "1f30477df9660294",
        "7631edb222835355"
    ],
    "4.2": [
        "2f828a26d2f17284",
        "293375c36672bca8",
        "a2b2b9d1ce0f2259",
        "83eaec0035e333f8",
        "20411d36d1c0738f"
    ],
    "4.3": [
        "0eef8e9d62363e71",
        "f2dea52e713229b2",
        "fe6aaf9fcaecd14a",
        "144eb2fc3c2f083c",
        "9180d43e3a943bba"
    ],
    "4.4": [
        "25b18314efba2a0b",
        "b4680f588e8122ae",
        "060d83297b230200",
        "de89b0a571fd03ea",
        "aa690f87994e421a"
    ],
    "5.1": [
        "42ec564ebfa1acd6",
        "b119438c618a7cb6",
        "ef98827474ebfc26",
        "b8ce9de2d7745e0c",
        "17db24bace882eda"
    ],
    "5.2": [
        "5102a47f4d582e07",
        "5f8a1e208658604d",
        "9552bf3073f6093e",
        "edfb36360eb6d8bf",
        "11934852a4df4196"
    ],
    "5.3": [
        "7b66be92b428397b",
        "939452c5a51bd6bd",
        "1b132430aafcc5ed",
        "de185417cd3f9300",
        "a90c38b07e29a71a"
    ],
    "5.4": [
        "193030e5e5f57a68",
        "dbe7611b313e5fd3",
        "bef768f2c2aa7a7e",
        "974120e36b84a861",
        "685ece0846eb9816"
    ],
    "6.1": [
        "bfca03ed6edb38b8",
        "d6247e4945698923",
        "12f02eeca3d8fb7b",
        "613431238ddb753f",
        "9a430f8dbd02b69d"
    ],
    "6.2": [
        "1c29586ef55aea2d",
        "1f296795af3d16d6",
        "6102f37b4da20c6c",
        "981bef1b5a07deb1",
        "a8cfcc7b014a3317"
    ],
    "6.3": [
        "7b49245df1b54227",
        "bd6faa0c029dbe0e",
        "ef3ceb85b09de3d4",
        "e7bf4571c828afd3",
        "837f4cc763b124ec"
    ],
    "6.4": [
        "c1eb3dadd7b24ef1",
        "4715c6c2e4db8af7",
        "6e11bda468c54d27",
        "7c6024d450cb3460",
        "b8625cad3813bbf8"
    ],
    "7.1": [
        "fb76220da47803b9",
        "013fc70180037f75",
        "dbd8e6617aa2ff8e",
        "9524bdf7a912c1e2",
        "c475c5da7f625583"
    ],
    "7.2": [
        "5e8e71e524b27b98",
        "7a9f44746a9da33b",
        "869df52471990e6b",
        "cbd4fe513701bc01",
        "4d3c7a01e5b0b6f7"
    ],
    "7.3": [
        "d1172937fb15cd7a",
        "3304b7b3158a79a2",
        "b5b7094849a82dfe",
        "dc6b5e2c0f8bc811",
        "89bcef9681538c1a"
    ],
    "7.4": [
        "83d40fd989047daf",
        "320564bd201ed98d",
        "ab2dac11544390a1",
        "d6b20ef35988a25a",
        "444d728af8adcea8"
    ],
    "8.1": [
        "5f270128bb837227",
        "28c85ad40cb366f0",
        "aa0527946c387edc",
        "2e7d164a3f2da59e",
        "d36265665ae79067"
    ],
    "8.2": [
        "029307e54c237b73",
        "0af43021520138ff",
        "046011a07830374e",
        "c89bfef9d1f4d408",
        "e90b64e56d587a91"
    ],
    "8.3": [
        "6e43b19c89283ad3",
        "b7997476637b780b",
        "e3e035e8108c5c08",
        "110f2d18e24815c0",
        "e0ed97a2f4ec82b8"
    ],
    "8.4": [
        "5fc45c23cbab278c",
        "0103895759d0d41b",
        "35948f8eb969b4f5",
        "db7aae2a560b38d1",
        "fa5774262df60a08"
    ],
    "9.1": [
        "2e45e77436c70d99",
        "69d42f07ad9a04b3",
        "80d2396f72219078",
        "11910a9fae13e1bd",
        "6c986b42ba21825c"
    ],
    "9.2": [
        "641a430110d4ee3f",
        "078c0e76f578e44f",
        "f9d5399272990f3f",
        "05090e548b43b45f",
        "f9d2c5e51d64c79a"
    ],
    "9.3": [
        "de0c376c57be636a",
        "063e7952b81afdbd",
        "3f997f7e54816fb6",
        "8e15eba31d060b5b",
        "fd01ecbbea0256ac"
    ],
    "9.4": [
        "ace23541698f3884",
        "2d0e8fbc3f96a739",
        "01bdfee6802ffc93",
        "49e21efb8ff48fb7",
        "de852cc8f196d2bf"
    ],
    "10.1": [
        "b3f9460db24b1210",
        "e74b8ea1e247d5fb",
        "6f435e6e5943e022",
        "24991cd104e2e28a",
        "af80da4a876db136"
    ],
    "10.2": [
        "04c377c8c7253f2a",
        "d144e38f2fb0e10f",
        "5a9bc190fc349185",
        "fbba53e587c10ea0",
        "5762abe2a63f0fc0"
    ],
    "10.3": [
        "e305e1adb932dcda",
        "44608f47e69519ad",
        "69cf67798b18f41c",
        "4346ae3ef4721f9d",
        "01e6509795dd3828"
    ],
    "10.4": [
        "e18c750c747e138f",
        "4a833fa0476309df",
        "95d512d68876a06d",
        "779e22fc4d1db05b",
        "2daa38ec03740452"
    ],
    "11.1": [
        "cdecf495b3eef9db",
        "db20271dc2c6062c",
        "adbdec690120128a",
        "abd7e40057fbce60",
        "ff0ac142d086b2d5"
    ],
    "11.2": [
        "873fd7916a1b26e6",
        "a38c9cb3e69dcdba",
        "a96a9cc5b533bd3e",
        "30b9a7c925968809",
        "ecb94dffb6d880a6"
    ],
    "11.3": [
        "71c21bca0b03532c",
        "d871da2d71e41c86",
        "1801072ed84d7479",
        "e1eda5721af3da2a",
        "b25898f7235ffcd6"
    ],
    "11.4": [
        "a80f004f20214d1f",
        "e0f2f722e46f353d",
        "98f9db75766c5b3a",
        "8ab1cc847a3d7fd0",
        "7f45280d0d14e82b"
    ]
}

EXAM_KEYS = {
    "exam-1": [
        "2d8982f14ca6836b",
        "d1bf9e1776b55bef",
        "3f642d6e846596c0",
        "3be98cfe4a184add"
    ],
    "exam-2": [
        "6abc4abe7ea656c6",
        "597173d4b9cace5b",
        "2ee2424fd5d1d2c6",
        "cbfba6ed007b79de"
    ],
    "exam-3": [
        "6ff6294ce735dbd0",
        "bb028d8c0fe4baeb",
        "791be794ed251587",
        "0d9e8d2cf21138f7"
    ],
    "exam-4": [
        "eec08cf5e77edd92",
        "c783ff0db8ce919b",
        "202344bf26514a11",
        "f6f30cd5ca6488b9"
    ],
    "exam-5": [
        "3adb503bda695f3a",
        "2ad8b75e119a41cb",
        "66b5e7bc9fbde702",
        "b7dfdfdee5d164cf"
    ],
    "exam-6": [
        "53a548491e948c15",
        "c88a7327565f8a2e",
        "9bb2c67ffa247a07",
        "d106dcd3832c479f"
    ],
    "exam-7": [
        "b8b689282872f54e",
        "a04d4abcf42c539e",
        "22daa44ff0d85367",
        "6f5f9d523d7762c9"
    ],
    "exam-8": [
        "cf464b8a3dba63d6",
        "3de30305db6db4fa",
        "fed93d908c2b04ab",
        "ff439ff958db6549"
    ],
    "exam-9": [
        "f795cde6d53c6bf4",
        "29ed4b9fb84b594b",
        "b93bcd66036a0cb5",
        "e7ef35dda5b199be"
    ],
    "exam-10": [
        "1d8035c64e24de6a",
        "ff0ddd50c68c6a15",
        "e10c65b435aadcf8",
        "fac1d57300da4187"
    ],
    "exam-11": [
        "8ba5ad64230ed80a",
        "ab119d2f4b508dda",
        "1fdcb7f59e8c4cf4",
        "166effcb35fc0c64"
    ]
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
    keys = EXAM_KEYS[lesson] if lesson.startswith("exam-") else ANSWER_KEYS[lesson]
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
