q1_Songs_On_Number_One_CD_2003 :=
SELECT song.songCode, song.songTitle, composedOf.trackNumber
FROM topCDs, cd, composedOf, song
WHERE topCDs.rating = 1
  AND topCDs.year = 2003
  AND topCDs.cdCode = cd.cdCode
  AND cd.cdCode = composedOf.cdCode
  AND composedOf.songCode = song.songCode
ORDER BY composedOf.trackNumber ASC;

q2_Top10CDs_Per_Group := 
SELECT musicalGroup.groupCode, musicalGroup.groupName, COUNT(*) AS numberOfTop10CDs
FROM musicalGroup, cd, topCDs
WHERE musicalGroup.groupCode = cd.groupCode
  AND cd.cdCode = topCDs.cdCode
  AND topCDs.rating <= 10
GROUP BY musicalGroup.groupCode, musicalGroup.groupName
ORDER BY numberOfTop10CDs DESC;

cd_Track_Counts := 
SELECT cd.cdCode, cd.year, COUNT(*) AS trackCount
FROM cd, composedOf
WHERE cd.cdCode = composedOf.cdCode
  AND cd.year >= 2000
GROUP BY cd.cdCode, cd.year;

q3_Track_Stats_By_Year := 
SELECT year, 
       MAX(trackCount) AS maxNumber, 
       MIN(trackCount) AS minNumber, 
       AVG(trackCount) AS avgNumber
FROM cd_Track_Counts
GROUP BY year
ORDER BY year ASC;

q4_Sales_By_Group_Label := 
SELECT cd.groupCode, musicalGroup.groupName, cd.labelID, recordingLabel.labelName, SUM(cd.numberSold)
FROM cd, musicalGroup, recordingLabel
WHERE cd.groupCode = musicalGroup.groupCode
  AND cd.labelID = recordingLabel.labelID
GROUP BY cd.groupCode, musicalGroup.groupName, cd.labelID, recordingLabel.labelName
ORDER BY 5 DESC;

top5Writers := 
SELECT DISTINCT writtenBy.artistID
FROM writtenBy, topSongs
WHERE writtenBy.songCode = topSongs.songCode
  AND topSongs.rating <= 5;

currentMembers := 
SELECT DISTINCT artistID
FROM member
WHERE toDate = 0;

q5_Independent_Top5_Artists := 
SELECT artist.artistID, artist.firstName, artist.lastName, artist.yearBorn
FROM artist, top5Writers
WHERE artist.artistID = top5Writers.artistID
  AND artist.artistID NOT IN (SELECT artistID FROM currentMembers)
ORDER BY artist.lastName, artist.firstName;