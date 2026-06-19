import json


# creates json files out of the data objects
def create_data():
    data = {
        "@context":"https://schema.org",
        "@type":"Movie",
        "name":"RoboCop",
        "image": {
            "@type": "ImageObject",
            "url": "https://de.web.img3.acsta.net/medias/nmedia/18/76/15/30/19279285.jpg"
        }
            ,
        "duration": "PT01H43M00S"
                    ,
            "genre": ["Action","Krimi","Sci-Fi"]
                ,
        "description": "Die nähere Zukunft in den USA: Detroit ist so gut wie pleite, der Privatisierungswahn hat selbst vor der Polizei nicht Halt gemacht. Sie wurde vom Großkonzern OCP übernommen, der das eigentliche Sagen in der heruntergekommenen Stadt hat. Der Vorstandsvorsitzende von OCP (Dan O’Herlihy) plant den Bau eines neuen Detroits, Delta City genannt, aber vorher müsste die Kriminalitätsrate in der Stadt massiv gesenkt werden. Die ist mittlerweile so hoch, dass Polizisten nur noch in schwerer Panzerung ihren Streifendienst versehen und trotzdem jede Woche Kollegen beerdigen müssen. Der OCP-Vizepräsident, Dick Jones (Ronny Cox), präsentiert die Lösung: Ein Polizeiroboter soll Abhilfe schaffen..."
                    ,
        "director":         {
        "@type": "Person",
            "url": "https://www.filmstarts.de/personen/7863.html",
            "name": "Paul Verhoeven"
        }
                                ,
                "actor": [        {
        "@type": "Person",
            "url": "https://www.filmstarts.de/personen/1513.html",
            "name": "Peter Weller"
        }
            ,
                {
        "@type": "Person",
            "url": "https://www.filmstarts.de/personen/5292.html",
            "name": "Nancy Allen"
        }
            ,
                {
        "@type": "Person",
            "url": "https://www.filmstarts.de/personen/2833.html",
            "name": "Dan O&#039;Herlihy"
        }
            ,
                {
        "@type": "Person",
            "url": "https://www.filmstarts.de/personen/621.html",
            "name": "Ronny Cox"
        }
                ]                ,
        "creator": [        {
        "@type": "Person",
        "name": "Michael Miner"
        }
            ,
                {
        "@type": "Person",
        "name": "Edward Neumeier"
        }
            ,
                {
        "@type": "Person",
        "name": "Frank Miller"
        }
                ]                ,
        "musicBy":         {
        "@type": "Person",
        "name": "Basil Poledouris"
        }

                    ,
        "trailer": {
            "@type": "VideoObject",
            "name": "RoboCop Trailer OV",
            "description": "RoboCop Trailer OV",
            "thumbnailUrl": "https://de.web.img3.acsta.net/r_640_360/videothumbnails/22/01/13/13/13/4027133.jpg",
            "thumbnail": {
                "@type": "ImageObject",
                "contentUrl": "https://de.web.img3.acsta.net/r_640_360/videothumbnails/22/01/13/13/13/4027133.jpg"
            },
                    "uploadDate": "2011-07-01",
                    "duration": "PT00H01M39S",
            "embedUrl": "https://player.filmstarts.de/19231615.html",
            "url": "https://www.filmstarts.de/kritiken/3085/trailer/19231615.html"
        }
                ,
        "aggregateRating": {
            "@type": "AggregateRating",
            "ratingValue": "4,0",
            "ratingCount": "301",
                    "reviewCount": "10",
                    "bestRating": "5",
            "worstRating": "0,5"
        }
    }

    data2 = {"@context": "https://schema.org", "@type": "Movie", "url": "https://www.imdb.com/title/tt0093870/",
     "name": "RoboCop",
     "image": "https://m.media-amazon.com/images/M/MV5BZTdiMzBlMDMtOWY1NS00YTI0LWIzNTgtM2ZiYWUxM2FhMzhkXkEyXkFqcGdeQXVyNjkwOTQ4MDE@._V1_.jpg",
     "description": "In einem dystopischen und von Verbrechen heimgesuchten Detroit kehrt ein tödlich verwundeter Polizist als mächtiger Cyborg zurück, der von versunkenen Erinnerungen heimgesucht wird.",
     "review": {"@type": "Review", "itemReviewed": {"@type": "Movie", "url": "https://www.imdb.com/title/tt0093870/"},
                "author": {"@type": "Person", "name": "Theo Robertson"}, "dateCreated": "2014-02-08",
                "inLanguage": "English", "name": "80s Classic That Didn&apos;t Need Remaking",
                "reviewBody": "In a crime ridden Detroit of the near future a corporate company OCP has the answer to fighting crime - invent a new type of policeman who won&apos;t go on strike . After the death of a policeman called Murphy they stick his body in to a metal shell . Murphy however can still remember a time when he was human \n\nI once did an evening film course called Talking Pictures which would involve watching a film then having a two hour group discussion on the film . I saw the filmography before the class started and the vast majority would be art house foreign cinema . The one exception was ROBOCOP and I knew instantly this was the one that was going to split the group right down the middle in to love it or hate it with no in between . True to form this how things worked out . Most the class despised it wondering why the class had to watch such a cartoonish commercial film . I however did state I loved it and considered it to be the third best SF movie of the 1980s behind THE TERMINATOR and ALIENS \n\nWhat makes ROBOCOP such a cerebral enjoyable film is the uncommon mix of social satire and no holds barred Verhoeven excess . While &quot; greed is good &quot; to a certain extent the idea of corporate capitalism is something to be rejected . A small self elected clique ruling over the Universe in order to maximise profits is a bad mix of capitalism meets self serving communism . Not so much a mixed economic system but more a combination of greedy speculators from one system being merged with the unthinking party loyalty of the other system . It&apos;s greed for money plus greed for power which is a marriage made in hell and being dead isn&apos;t enough to make you escape the clutches of OCP and the film revolves around the human element of Murphy remembering who he once was and it&apos;s this that is at the core of the movie \n\nOf course Verhoeven isn&apos;t a director who does sentimental mawkish stuff and I doubt if the audience was wanting to see a Walt Disney film . What they were wanting to see was bad things happen to very bad people and you can&apos;t help cheering as criminals get killed , maimed , mutilated and in one case melted . It&apos;s a violent film but one that is so cartoonish that the violence is not to be taken seriously , a fact reflected in the loud slightly unrealistic acting style . This attitude wasn&apos;t enough to stop its British network premiere on ITV becoming farcical with a TV version being broadcast with notorious lines like &quot; you gonna be a bad mother crusher &quot; along with key scenes like the ones with mister melty conspicuous by their absence \n\nThere is of course a new version of ROBOCOP hitting the cinema this week but is a film I have no interest in watching judging by the clips I&apos;ve seen of it . It&apos;s strange to think that another Verhoeven classic TOTAL RECALL was also recently remade . As it stands the original ROBOCOP remains one of the greatest genre films from the 1980s containing wit , satire and enjoyably mean carnage",
                "reviewRating": {"@type": "Rating", "worstRating": 1, "bestRating": 10, "ratingValue": 8}},
     "aggregateRating": {"@type": "AggregateRating", "ratingCount": 283018, "bestRating": 10, "worstRating": 1,
                         "ratingValue": 7.6}, "contentRating": "R", "genre": ["Action", "Krimi", "Science-Fiction"],
     "datePublished": "1988-01-07", "keywords": "Roboter,police,Cyborg,graphic violence,robocop",
     "trailer": {"@type": "VideoObject", "name": "Robocop (1987)",
                 "embedUrl": "https://www.imdb.com/video/imdb/vi2038694169", "thumbnail": {"@type": "ImageObject",
                                                                                           "contentUrl": "https://m.media-amazon.com/images/M/MV5BZWJhMWUzMTMtM2FlNy00NDFhLTk5OTctNWIwMDAzYmE0OWM4XkEyXkFqcGdeQW1yb3NzZXI@._V1_.jpg"},
                 "thumbnailUrl": "https://m.media-amazon.com/images/M/MV5BZWJhMWUzMTMtM2FlNy00NDFhLTk5OTctNWIwMDAzYmE0OWM4XkEyXkFqcGdeQW1yb3NzZXI@._V1_.jpg",
                 "url": "https://www.imdb.com/video/vi2038694169/",
                 "description": "In a dystopic and crime-ridden Detroit, a terminally wounded cop returns to the force as a powerful cyborg haunted by submerged memories. ",
                 "duration": "PT31S", "uploadDate": "2008-04-11T15:54:12Z"},
     "actor": [{"@type": "Person", "url": "https://www.imdb.com/name/nm0000693/", "name": "Peter Weller"},
               {"@type": "Person", "url": "https://www.imdb.com/name/nm0000262/", "name": "Nancy Allen"},
               {"@type": "Person", "url": "https://www.imdb.com/name/nm0641397/", "name": "Dan O&apos;Herlihy"}],
     "director": [{"@type": "Person", "url": "https://www.imdb.com/name/nm0000682/", "name": "Paul Verhoeven"}],
     "creator": [{"@type": "Organization", "url": "https://www.imdb.com/company/co0001995/"},
                 {"@type": "Person", "url": "https://www.imdb.com/name/nm0627159/", "name": "Edward Neumeier"},
                 {"@type": "Person", "url": "https://www.imdb.com/name/nm0591160/", "name": "Michael Miner"}],
     "duration": "PT1H42M"}

    data3 = {
    "@context":"https://schema.org",
    "@type":"Movie",
    "name":"Shutter Island",
    "image": {
        "@type": "ImageObject",
        "url": "https://de.web.img3.acsta.net/medias/nmedia/18/72/19/78/19283028.jpg"
    }
        ,
    "duration": "PT02H17M00S"
                ,
        "genre":  "Thriller"
            ,
    "description": "US-Marshal Teddy Daniels (Leonardo DiCaprio) hat mit Chuck Aule (Mark Ruffalo) einen neuen Partner. Die zwei Ermittler reisen nach Shutter Island, einer abgelegenen Insel vor der US-Ostküste, auf der Gewaltverbrecher einsitzen. Eine Patientin (Emily Mortimer) ist verschwunden, ihren Verbleib gilt es zu klären. Doch als die Bundesbeamten die Anstalt erreichen, stoßen sie auf eine Mauer des Schweigens. Der ärztliche Leiter Dr. Cawley (Ben Kingsley) verweigert den Cops die Akteneinsicht und seine Mitarbeiter antworten nur widerwillig. Schnell finden Daniels und Aule heraus, dass die entflohene Patientin Hilfe bei ihrem Entkommen hatte. Irgendetwas stimmt nicht auf der Insel, da ist sich der Marshal sicher. Er vermutet, dass im Ashecliffe Hospital geheime Experimente an lebenden Patienten durchgeführt werden. Ferner macht ihm immer noch der Tod seiner geliebten Frau Dolores (Michelle Williams) zu schaffen, die in ihrem Appartement bei einem Brand erstickte…"
                ,
    "director":         {
    "@type": "Person",
        "url": "https://www.filmstarts.de/personen/852.html",
        "name": "Martin Scorsese"
    }
                            ,
            "actor": [        {
    "@type": "Person",
        "url": "https://www.filmstarts.de/personen/12972.html",
        "name": "Leonardo DiCaprio"
    }
        ,
            {
    "@type": "Person",
        "url": "https://www.filmstarts.de/personen/25190.html",
        "name": "Mark Ruffalo"
    }
        ,
            {
    "@type": "Person",
        "url": "https://www.filmstarts.de/personen/6556.html",
        "name": "Ben Kingsley"
    }
        ,
            {
    "@type": "Person",
        "url": "https://www.filmstarts.de/personen/28642.html",
        "name": "Michelle Williams"
    }
            ]                ,
    "creator": [        {
    "@type": "Person",
    "name": "Laeta Kalogridis"
    }
        ,
            {
    "@type": "Person",
    "name": "Dennis Lehane"
    }
            ]
                ,
    "trailer": {
        "@type": "VideoObject",
        "name": "Shutter Island Trailer DF",
        "description": "Shutter Island Trailer DF",
        "thumbnailUrl": "https://de.web.img3.acsta.net/r_640_360/medias/nmedia/18/68/60/45/18905411_fa.jpg",
        "thumbnail": {
            "@type": "ImageObject",
            "contentUrl": "https://de.web.img3.acsta.net/r_640_360/medias/nmedia/18/68/60/45/18905411_fa.jpg"
        },
                "uploadDate": "2009-07-15",
                "duration": "PT00H02M18S",
        "embedUrl": "https://player.filmstarts.de/18905411.html",
        "url": "https://www.filmstarts.de/kritiken/132039/trailer/18905411.html"
    }
            ,
    "aggregateRating": {
        "@type": "AggregateRating",
        "ratingValue": "4,3",
        "ratingCount": "3303",
                "reviewCount": "109",
                "bestRating": "5",
        "worstRating": "0,5"
    }
    }



    # File path for the JSON file
    file_path = "data.json"

    # Writing data to JSON file
    with open(file_path, 'w') as json_file:
        json.dump(data, json_file, indent=4)

    # File path for the JSON file
    file_path = "data2.json"

    # Writing data to JSON file
    with open(file_path, 'w') as json_file:
        json.dump(data2, json_file, indent=4)

create_data()