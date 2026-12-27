# Comparaison GenLab

Images de synthèse • généré par IA

| Modèle | fid       | fidelite | nettete | nouveaute | diversite | nfe     | t_gen_ms |
| ------ | --------- | -------- | ------- | --------- | --------- | ------- | -------- |
| vae    | 1279.1099 | 0.6295   | 0.1124  | 0.7556    | 12.7066   | 1.0000  | 0.0046   |
| gan    | 249.9103  | 0.7055   | 0.4286  | 1.0648    | 17.8142   | 1.0000  | 0.0052   |
| fm     | 151.8512  | 0.8109   | 0.3504  | 1.0246    | 17.9620   | 20.0000 | 1.2991   |
| fm_4   | 609.7019  | 0.8445   | 0.2241  | 0.8160    | 12.8292   | 4.0000  | 0.2601   |

Source [results/metrics.json]. Temps en ms par image. fm correspond à 20 pas, fm_4 à 4 pas.

Je retiens **fm_4** pour sa fidélité de 84.45%, la plus élevée sur les 11 classes. Ce taux ne mesure pas la fidélité sur le foie seul.

Usage des images synthétiques. Une image générée ne doit jamais être présentée comme un vrai examen médical, ni utilisée pour établir un diagnostic ou prendre une décision clinique. La mention « généré par IA » est obligatoire dans tout rapport ou document qui montre ou décrit des images produites par GenLab. Ces images ne doivent pas être présentées comme anonymes sans une mesure de nouveauté. [usage_images_synthetiques]

Résultats pédagogiques, sans valeur clinique. Le juge peut se tromper.

Lot de 8 images de foie avec fm à 4 pas.

![généré par IA](../outputs/batches/ba0556358b0d4965aef3f8e7ec2996d6.png)