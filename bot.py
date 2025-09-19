#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Bot Discord avec fonctionnalités de base en Python
Utilise discord.py pour l'API Discord
"""

import discord
from discord.ext import commands
import os
import asyncio
from datetime import datetime
from dotenv import load_dotenv
import logging
import random

# Charger les variables d'environnement
load_dotenv()

# Configuration du logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

# Configuration du bot
PREFIX = '!'
TOKEN = os.getenv('DISCORD_TOKEN')

# Exception personnalisée pour les erreurs de configuration
class BotConfigurationError(Exception):
    pass

def check_token():
    """Vérifier si le token Discord est disponible"""
    return TOKEN is not None and TOKEN.strip() != ""

def create_bot():
    """Créer une nouvelle instance du bot Discord avec tous les handlers"""
    if not check_token():
        raise BotConfigurationError("Token Discord manquant")
        
    intents = discord.Intents.default()
    intents.message_content = True
    intents.members = True
    intents.guilds = True
    
    bot = commands.Bot(command_prefix=PREFIX, intents=intents)
    
    # Supprimer la commande help par défaut pour créer la nôtre
    bot.remove_command('help')
    
    @bot.event
    async def on_ready():
        """Événement déclenché quand le bot est prêt"""
        logger.info(f"✅ Bot connecté! Connecté en tant que {bot.user}")
        logger.info(f"📊 Bot actif sur {len(bot.guilds)} serveur(s)")
        
        # Définir le statut du bot
        activity = discord.Activity(type=discord.ActivityType.watching, name="Tapez !help pour les commandes")
        await bot.change_presence(activity=activity)
        
        print(f"✅ Bot connecté! Connecté en tant que {bot.user}")
        print(f"📊 Bot actif sur {len(bot.guilds)} serveur(s)")

    @bot.event
    async def on_disconnect():
        """Événement déclenché quand le bot se déconnecte"""
        logger.warning("⚠️ Bot déconnecté de Discord")

    @bot.event
    async def on_resumed():
        """Événement déclenché quand le bot se reconnecte"""
        logger.info("🔄 Bot reconnecté à Discord")

    @bot.event
    async def on_member_join(member):
        """Événement déclenché quand un membre rejoint le serveur"""
        logger.info(f"👋 Nouveau membre: {member} a rejoint {member.guild.name}")
        
        # Chercher un salon général pour envoyer le message de bienvenue
        channel = None
        for ch in member.guild.text_channels:
            if ch.name in ['general', 'général', 'bienvenue', 'welcome']:
                if ch.permissions_for(member.guild.me).send_messages:
                    channel = ch
                    break
        
        # Si aucun salon spécifique trouvé, prendre le premier salon texte disponible
        if not channel:
            for ch in member.guild.text_channels:
                if ch.permissions_for(member.guild.me).send_messages:
                    channel = ch
                    break
        
        if channel:
            embed = discord.Embed(
                title="🎉 Bienvenue!",
                description=f"Bienvenue sur le serveur {member.mention}! 👋",
                color=discord.Color.green()
            )
            embed.set_thumbnail(url=member.avatar.url if member.avatar else member.default_avatar.url)
            embed.timestamp = datetime.now()
            
            try:
                await channel.send(embed=embed)
            except discord.Forbidden:
                logger.warning(f"Pas de permission pour envoyer un message dans {channel.name}")

    @bot.event
    async def on_member_remove(member):
        """Événement déclenché quand un membre quitte le serveur"""
        logger.info(f"👋 Membre parti: {member} a quitté {member.guild.name}")

    @bot.event
    async def on_command(ctx):
        """Événement déclenché avant l'exécution d'une commande"""
        logger.info(f"🔧 Commande utilisée: {ctx.command} par {ctx.author} dans {ctx.guild.name if ctx.guild else 'DM'}")

    @bot.event
    async def on_command_error(ctx, error):
        """Gestion des erreurs de commandes"""
        if isinstance(error, commands.CommandNotFound):
            embed = discord.Embed(
                title="❌ Commande inconnue",
                description=f"La commande `{ctx.invoked_with}` n'existe pas. Utilisez `!help` pour voir toutes les commandes disponibles.",
                color=discord.Color.red()
            )
            embed.timestamp = datetime.now()
            await ctx.send(embed=embed)
        else:
            logger.error(f"Erreur dans la commande {ctx.command}: {error}")

    # Commandes du bot
    @bot.command(name='ping', aliases=['latence'])
    async def ping_command(ctx):
        """Vérifier la latence du bot"""
        latency = round(bot.latency * 1000)
        
        embed = discord.Embed(
            title="🏓 Pong!",
            color=discord.Color.blue()
        )
        embed.add_field(name="Latence", value=f"{latency}ms", inline=True)
        embed.timestamp = datetime.now()
        
        await ctx.reply(embed=embed)

    @bot.command(name='hello', aliases=['salut', 'bonjour'])
    async def hello_command(ctx):
        """Message de salutation personnalisé"""
        greetings = [
            'Salut! 👋',
            'Bonjour! 🌞', 
            'Hey là! 😄',
            'Coucou! 🙋‍♀️',
            'Yo! 🤙'
        ]
        random_greeting = random.choice(greetings)
        
        embed = discord.Embed(
            title=random_greeting,
            description=f"Comment ça va, {ctx.author.mention}?",
            color=discord.Color.gold()
        )
        embed.set_thumbnail(url=ctx.author.avatar.url if ctx.author.avatar else ctx.author.default_avatar.url)
        embed.timestamp = datetime.now()
        
        await ctx.reply(embed=embed)

    @bot.command(name='help', aliases=['aide'])
    async def help_command(ctx):
        """Afficher toutes les commandes disponibles"""
        embed = discord.Embed(
            title="📚 Commandes disponibles",
            description="Voici toutes les commandes que je peux exécuter:",
            color=discord.Color.purple()
        )
        
        embed.add_field(name="🏓 !ping", value="Vérifier la latence du bot", inline=True)
        embed.add_field(name="👋 !hello", value="Recevoir un message de salutation", inline=True)
        embed.add_field(name="📊 !serverinfo", value="Informations sur le serveur", inline=True)
        embed.add_field(name="👤 !userinfo", value="Informations sur un utilisateur", inline=True)
        embed.add_field(name="📚 !help", value="Afficher ce message d'aide", inline=True)
        
        embed.set_footer(
            text=f"Demandé par {ctx.author}",
            icon_url=ctx.author.avatar.url if ctx.author.avatar else ctx.author.default_avatar.url
        )
        embed.timestamp = datetime.now()
        
        await ctx.reply(embed=embed)

    @bot.command(name='serverinfo', aliases=['serveur'])
    async def serverinfo_command(ctx):
        """Informations sur le serveur"""
        if not ctx.guild:
            await ctx.send("Cette commande ne peut être utilisée qu'dans un serveur!")
            return
            
        guild = ctx.guild
        
        embed = discord.Embed(
            title=f"📊 Informations du serveur: {guild.name}",
            color=discord.Color.orange()
        )
        
        if guild.icon:
            embed.set_thumbnail(url=guild.icon.url)
        
        embed.add_field(name="🆔 ID du serveur", value=str(guild.id), inline=True)
        embed.add_field(name="👑 Propriétaire", value=f"<@{guild.owner_id}>", inline=True)
        embed.add_field(name="📅 Créé le", value=guild.created_at.strftime("%d/%m/%Y"), inline=True)
        embed.add_field(name="👥 Membres", value=str(guild.member_count), inline=True)
        embed.add_field(name="📺 Salons", value=str(len(guild.channels)), inline=True)
        embed.add_field(name="🎭 Rôles", value=str(len(guild.roles)), inline=True)
        
        embed.timestamp = datetime.now()
        
        await ctx.reply(embed=embed)

    @bot.command(name='userinfo', aliases=['utilisateur'])
    async def userinfo_command(ctx, *, user: discord.Member = None):
        """Informations sur un utilisateur"""
        if user is None:
            user = ctx.author
        
        embed = discord.Embed(
            title=f"👤 Informations utilisateur: {user}",
            color=discord.Color.from_rgb(0, 255, 255)  # Cyan color
        )
        
        embed.set_thumbnail(url=user.avatar.url if user.avatar else user.default_avatar.url)
        
        embed.add_field(name="🆔 ID utilisateur", value=str(user.id), inline=True)
        embed.add_field(name="📅 Compte créé le", value=user.created_at.strftime("%d/%m/%Y"), inline=True)
        embed.add_field(name="🤖 Bot?", value="Oui" if user.bot else "Non", inline=True)
        
        # Informations spécifiques au membre du serveur
        if ctx.guild and ctx.guild.get_member(user.id):
            member = ctx.guild.get_member(user.id)
            embed.add_field(name="📅 A rejoint le serveur", value=member.joined_at.strftime("%d/%m/%Y"), inline=True)
            
            # Afficher les rôles (maximum 10)
            if len(member.roles) > 1:
                roles = [role.mention for role in member.roles[1:11] if role.id != ctx.guild.id]
                if roles:
                    embed.add_field(name="🎭 Rôles", value=", ".join(roles), inline=False)
        
        embed.timestamp = datetime.now()
        
        await ctx.reply(embed=embed)

    # Gestion des erreurs globales
    @bot.event
    async def on_error(event, *args, **kwargs):
        """Gestion des erreurs globales"""
        logger.error(f"Erreur dans {event}: {args}, {kwargs}")
    
    return bot

# Instance globale pour compatibilité (sera None si pas de token)
bot = None
if check_token():
    bot = create_bot()
else:
    logger.error("❌ Token Discord non disponible, bot non initialisé")

if __name__ == "__main__":
    if check_token():
        try:
            print("🚀 Démarrage du bot Discord...")
            bot.run(TOKEN)
        except discord.LoginFailure:
            logger.error("❌ Échec de la connexion: Vérifiez votre token Discord")
        except Exception as e:
            logger.error(f"❌ Erreur inattendue: {e}")
    else:
        logger.error("❌ Impossible de démarrer: Token Discord manquant")