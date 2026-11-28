from django.db import models

# Create your models here.
class Personagem(models.Model):
    nome = models.CharField(max_length=100)
    jogador = models.CharField(max_length=100)
    raca = models.CharField(choices=[
        ('Humano', 'Humano'),
        ('Elfo', 'Elfo'),
        ('Anão', 'Anão'),
        ('Suraggel  (Aggelus)', 'Suraggel (Aggelus)'),
        ('Dahllan', 'Dahllan'),
        ('Goblin', 'Goblin'),
        ('Lefou', 'Lefou'),
        ('Minotauro', 'Minotauro'),
        ('Qareen', 'Qareen'),
        ('Golem', 'Golem'),
        ('Hynne', 'Hynne'),
        ('Kliren', 'Kliren'),
        ('Meudsa', 'Meudsa'),
        ('Osteon', 'Osteon'),
        ('Sereia', 'Sereia'),
        ('Sílfide', 'Sílfide'),
        ('Suraggel (Sulfure)', 'Suraggel (Sulfure)'),
        ('Trog', 'Trog'),])

    origem = models.CharField(choices=[
        ('Acólito', 'Acólito'),
        ('Amigo dos Animais', 'Amigo dos Animais'),
        ('Amnésico', 'Amnésico'),
        ('Aristocrata', 'Aristocrata'),
        ('Artesão', 'Artesão'),
        ('Artista', 'Artista'),
        ('Assistente de Laboratório', 'Assistente de Laboratório'),
        ('Batedor', 'Batedor'),
        ('Capanga', 'Capanga'),
        ('Charlatão', 'Charlatão'),
        ('Circense', 'Circense'),
        ('Criminoso', 'Criminoso'),
        ('Curandeiro', 'Curandeiro'),
        ('Eremita', 'Eremita'),
        ('Escravo', 'Escravo'),
        ('Estudioso', 'Estudioso'),
        ('Fazendeiro', 'Fazendeiro'),
        ('Forasteiro', 'Forasteiro'),
        ('Gladiador', 'Gladiador'),
        ('Guarda', 'Guarda'),
        ('Herdeiro', 'Herdeiro'),
        ('Herói Camponês', 'Herói Camponês'),
        ('Marujo', 'Marujo'),
        ('Mateiro', 'Matreiro'),
        ('Membro de Guilda', 'Membro de Guilda'),
        ('Mercador', 'Mercador'),
        ('Minerador', 'Minerador'),
        ('Nômade', 'Nômade'),
        ('Pivete', 'Pivete'),
        ('Refugiado', 'Refugiado'),
        ('Seguidor', 'Seguidor'),
        ('Selvagem', 'Selvagem'),
        ('Soldado', 'Soldado'),
        ('Taverneiro', 'Taverneiro'),
        ('Trabalhador', 'Trabalhador'),
    ])
        
    Divindade = models.CharField(choices=[
        ('Aharadak', 'Aharadak'),
        ('Oceano', 'Oceano'),
        ('Tenebra', 'Tenebra'),
        ('Valkaria', 'Valkaria'),
        ('Wynna', 'Wynna'),
        ('Lena', 'Lena'),
        ('Sszzaas', 'Sszzaas'),
        ('Thyatis', 'Thyatis'),
        ('Arsenal', 'Arsenal'),
        ('Tanna-Toh', 'Tanna-Toh'),
        ('Allihanna', 'Allihanna'),
        ('Marah', 'Marah'),
        ('Kallyadranoch', 'Kallyadranoch'),
        ('Khalmyr', 'Khalmyr'),
        ('Thworn', 'Thworn'),
        ('Hyninne', 'Hyninne'),
        ('Azgher', 'Azgher'),
        ('Lin-Wu', 'Lin-Wu'),
        ('Megalokk', 'Megalokk'),
        ('Nimb', 'Nimb'),
        ])

    classe = models.CharField(choices=[
        ('Arcanista', 'Arcanista'),
        ('Bardo', 'Bardo'),
        ('Clérigo', 'Clérigo'),
        ('Druida', 'Druida'),
        ('Guerreiro', 'Guerreiro'),
        ('Ladino', 'Ladino'),
        ('Paladino', 'Paladino'),
        ('Bárbaro', 'Bárbaro'),
        ('Bucaneiro', 'Bucaneiro'),
        ('Caçador', 'Caçador'),
        ('Cavaleiro', 'Cavaleiro'),
        ('Inventor', 'Inventor'),
        ('Lutador', 'Lutador'),
        ('Nobre', 'Nobre'),
    ])
    nivel = models.IntegerField()
    xp = models.IntegerField()
    vida = models.IntegerField()
    mana = models.IntegerField()
    forca = models.IntegerField()
    destreza = models.IntegerField()
    constituicao = models.IntegerField()
    inteligencia = models.IntegerField()
    sabedoria = models.IntegerField()
    carisma = models.IntegerField()
    deslocamento = models.IntegerField()



    def __str__(self):
        return self.nome