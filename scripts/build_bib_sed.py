bib_entries = [
    ("Abdul Goffar, E., Eliviani, R. dan Ayu Wulandhari, L.", "[1] E. Abdul Goffar, R. Eliviani, dan L. Ayu Wulandhari"),
    ("Ayele, M.K., Baye, G.A., Yesuf, S.H., Engda, A.A. dan Mitiku, E.T.", "[2] Ayele, M.K., G.A. Baye, S.H. Yesuf, A.A. Engda, dan E.T. Mitiku"),
    ("Banjar, M.F., Irawati, Umar, F. dan Hayati, L.N.", "[3] M.F. Banjar, Irawati, F. Umar, dan L.N. Hayati"),
    ("Bhavnani, S., Mukherjee, D., Bhopal, S., Sharma, K.K., Dasgupta, J., Divan, G., Soremekun, S., Roy, R., Kirkwood, B. dan Patel, V.", "[4] Bhavnani, S., D. Mukherjee, S. Bhopal, K.K. Sharma, J. Dasgupta, G. Divan, S. Soremekun, R. Roy, B. Kirkwood, dan V. Patel"),
    ("Bitew, F.H., Sparks, C.S. dan Nyarko, S.H.", "[5] Bitew, F.H., C.S. Sparks, dan S.H. Nyarko"),
    ("Breiman, L.", "[6] Breiman, L."),
    ("Chawla, N.V., Bowyer, K.W., Hall, L.O. dan Kegelmeyer, W.P.", "[7] Chawla, N.V., K.W. Bowyer, L.O. Hall, dan W.P. Kegelmeyer"),
    ("Chen, T. dan Guestrin, C.", "[8] Chen, T. dan C. Guestrin"),
    ("Gustriansyah, R., Suhandi, N., Puspasari, S. dan Sanmorino, A.", "[9] R. Gustriansyah, N. Suhandi, S. Puspasari, dan A. Sanmorino"),
    ("Hasdyna, N., Dinata, R.K., Rahmi dan Fajri, T.I.", "[10] N. Hasdyna, R.K. Dinata, Rahmi, dan T.I. Fajri"),
    ("Hendy, A., Ibrahim, R.K., Abdelaliem, S.M.F., Zaher, A., Alkubati, S.A., El-kader, R.G.A. dan Hendy, A.", "[11] Hendy, A., R.K. Ibrahim, S.M.F. Abdelaliem, A. Zaher, S.A. Alkubati, R.G.A. El-kader, dan A. Hendy"),
    ("Kementerian Kesehatan Republik Indonesia (2020)", "[12] Kementerian Kesehatan Republik Indonesia (2020)"),
    ("Mgomezulu, W.R., Thangata, P., Mkandawire, B.L. dan Amoah, N.", "[13] Mgomezulu, W.R., P. Thangata, B.L. Mkandawire, dan N. Amoah"),
    ("Mulyaningsih, T., Mohanty, I., Widyaningsih, V., Gebremedhin, T.A., Miranti, R. dan Wiyono, W.H.", "[14] T. Mulyaningsih, I. Mohanty, V. Widyaningsih, T.A. Gebremedhin, R. Miranti, dan W.H. Wiyono"),
    ("Ndagijimana, S., Kabano, I.H., Masabo, E. dan Ntaganda, J.M.", "[15] Ndagijimana, S., I.H. Kabano, E. Masabo, dan J.M. Ntaganda"),
    ("Pratiwi, R., Pramono, A. dan Hardaningsih, G.", "[16] R. Pratiwi, A. Pramono, dan G. Hardaningsih"),
    ("Puspita, E.R. dan Kartikasari, M.D.", "[17] E.R. Puspita dan M.D. Kartikasari"),
    ("Religia, Y., Nugroho, A. dan Hadikristanto, W.", "[18] Y. Religia, A. Nugroho, dan W. Hadikristanto"),
    ("Shen, H., Zhao, H. dan Jiang, Y.", "[19] Shen, H., H. Zhao, dan Y. Jiang"),
    ("Sinaga, M.D., Hayati, R.S. dan Rahayu, N.", "[20] M.D. Sinaga, R.S. Hayati, dan N. Rahayu"),
    ("Sinharoy, S., Reese, H., Clasen, T. dan Sinharoy, S.S.", "[21] Sinharoy, S., H. Reese, T. Clasen, dan S.S. Sinharoy"),
    ("Strobl, C., Boulesteix, A.-L., Zeileis, A. dan Hothorn, T.", "[22] Strobl, C., A.-L. Boulesteix, A. Zeileis, dan T. Hothorn"),
    ("Wolpert, D.H.", "[23] Wolpert, D.H."),
    ("World Health Organization (2006)", "[24] World Health Organization (2006)"),
]

with open(r'c:\xampp\src\SKRIPSI\bib_updates.sed', 'w', encoding='utf-8') as f:
    for old, new in bib_entries:
        f.write(f"s#{old}#{new}#\n")

print("Created bib_updates.sed")
