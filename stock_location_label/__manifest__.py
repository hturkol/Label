# -*- coding: utf-8 -*-
{
    'name': "Stock Location Label 100x135",

    'summary': "Konumlar için 100x135mm yatay QR etiketi",

    'description': """Stok konumları için 100mm x 135mm yatay QR etiketi
    (Landscape ile 135x100mm fiziksel çıktı).

- Üstte çerçeveli büyük konum adı, altta ok işareti ve büyük QR kod
  (konumun barkodunu kodlar, mobil taramaya uygun).
- İki yön varyantı: normal (aşağı ok) ve ÜST (yukarı ok) etiketi.
- Konum listesi/form görünümünde Yazdır menüsüne eklenir.""",

    'author': "Projet Solutions",
    'website': "https://projet.solutions",

    'category': 'Inventory/Inventory',
    'version': '19.0.1.17.0',

    'depends': [
        'stock',
    ],

    'data': [
        'report/location_label_report.xml',
    ],
    'license': 'LGPL-3',
    'installable': True,
    'auto_install': False,
}
